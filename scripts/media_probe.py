"""Bounded HLS byte-range verification; preserve URLs/headers, never log bodies."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
import urllib.parse
import urllib.request

LIMIT=262144
DECODE_LIMIT = 8 * 1024 * 1024

def attrs(line):
    return {k:a or b for k,a,b in re.findall(r'([A-Z0-9-]+)=(?:"([^"]*)"|([^,]*))',line)}

def byte_range(value):
    match=re.fullmatch(r'([1-9]\d*)@([0-9]+)',value or '')
    if not match:raise ValueError('explicit-byte-range-required')
    length,start=map(int,match.groups())
    if length>2**53 or start>2**53:raise ValueError('byte-range-too-large')
    return start,length

def read_range(url,headers,start,length,limit=LIMIT):
    size=min(length,limit);end=start+size-1
    with urllib.request.urlopen(urllib.request.Request(url,headers={**headers,'Range':f'bytes={start}-{end}'}),timeout=12) as response:
        raw=response.read(size+1);status=response.status
        content=response.headers.get('Content-Range','')
    match=re.fullmatch(r'bytes (\d+)-(\d+)/(?:\d+|\*)',content,re.I)
    if status!=206 or not match or int(match[1])!=start or int(match[2])!=end or len(raw)!=size:
        raise ValueError('byte-range-not-honored')
    return raw


def decode_video_sample(data, complete):
    """Decode only local bytes. Force a media demuxer and disallow network protocols."""
    executable = shutil.which('ffmpeg')
    if not executable:
        return dict(status='unverified', reason='ffmpeg-unavailable')
    if boxes(data):
        demuxer = 'mp4'
    elif len(data) > 376 and data[0] == data[188] == data[376] == 0x47:
        demuxer = 'mpegts'
    else:
        return dict(status='unverified', reason='unrecognized-video-container')
    try:
        process = subprocess.run(
            [executable, '-hide_banner', '-nostdin', '-v', 'error', '-xerror', '-max_alloc', '67108864',
             '-protocol_whitelist', 'pipe', '-threads', '1', '-f', demuxer,
             '-i', 'pipe:0', '-map', '0:v:0', '-frames:v', '3',
             '-progress', 'pipe:1', '-f', 'null', '-'],
            input=data, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=12,
        )
    except subprocess.TimeoutExpired:
        return dict(status='unverified', reason='decoder-timeout')
    frames = max((int(n) for n in re.findall(rb'^frame=([0-9]+)',process.stdout,re.M)),default=0)
    if frames >= 3 and process.returncode == 0:
        return dict(status='decoded', frames=frames)
    return dict(status='failed' if complete else 'unverified', frames=frames,
                reason='video-decode-failed' if complete else 'bounded-video-sample-inconclusive')


def probe_video_start(item):
    """Fetch one startup sample for an explicitly selected maintenance case."""
    started = time.monotonic()
    stage = 'playlist' if item.get('format') == 'm3u8' else 'media'

    def read(url, limit, ranged=False):
        if urllib.parse.urlsplit(url).scheme != 'https':
            raise ValueError('unsupported-media-url')
        headers = item['headers']
        if ranged:
            headers = {**headers, 'Range': f'bytes=0-{limit - 1}'}
        with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=10) as response:
            data = response.read(limit + 1)
            whole_range = response.headers.get('Content-Range') == f'bytes 0-{len(data)-1}/{len(data)}'
            complete = len(data) <= limit and (response.status == 200 or response.status == 206 and whole_range)
            return data[:limit], response.url, complete

    def media(url, span, limit):
        if urllib.parse.urlsplit(url).scheme != 'https':
            raise ValueError('unsupported-media-url')
        if span:
            start,length = byte_range(span)
            return read_range(url,item['headers'],start,length,limit), length <= limit
        data,_,complete = read(url,limit)
        return data,complete

    try:
        if item['format'] == 'mp4':
            sample,_,complete = read(item['url'],DECODE_LIMIT,ranged=True)
        elif item['format'] == 'm3u8':
            url = item['url']
            for _ in range(3):
                raw,base,complete = read(url,LIMIT)
                lines = [line.strip() for line in raw.decode('utf-8-sig').splitlines() if line.strip()]
                if not complete or not lines or lines[0] != '#EXTM3U':
                    return dict(status='unverified',reason='playlist-invalid-or-oversized',stage=stage)
                if any(line.startswith('#EXT-X-SESSION-KEY:') and attrs(line).get('METHOD') != 'NONE'
                       for line in lines):
                    return dict(status='unverified',reason='encrypted-media-not-sampled',stage=stage)
                variants = [lines[i+1] for i,line in enumerate(lines[:-1])
                            if line.startswith('#EXT-X-STREAM-INF:') and not lines[i+1].startswith('#')]
                if not variants:
                    break
                url = urllib.parse.urljoin(base,variants[0])
            else:
                return dict(status='unverified',reason='playlist-nesting-limit',stage=stage)
            initialization,span = {},None
            for line in lines[1:]:
                if line.startswith('#EXT-X-KEY:') and attrs(line).get('METHOD') != 'NONE':
                    return dict(status='unverified',reason='encrypted-media-not-sampled',stage=stage)
                if line.startswith('#EXT-X-MAP:'):
                    initialization = attrs(line)
                elif line.startswith('#EXT-X-BYTERANGE:'):
                    span = line.partition(':')[2]
                elif not line.startswith('#'):
                    stage = 'media'
                    init = b''
                    if initialization:
                        init,init_complete = media(urllib.parse.urljoin(base,initialization['URI']),initialization.get('BYTERANGE'),LIMIT)
                        if not init_complete:
                            return dict(status='unverified',reason='initialization-inconclusive',stage=stage)
                    fragment,complete = media(urllib.parse.urljoin(base,line),span,DECODE_LIMIT-len(init))
                    sample = init + fragment
                    break
            else:
                return dict(status='unverified',reason='empty-media-playlist',stage=stage)
        else:
            return dict(status='unverified',reason='format-not-supported',stage=stage)
        fetched = round(time.monotonic()-started,2)
        return {**decode_video_sample(sample,complete),'stage':'decode',
                'sample_bytes':len(sample),'fetch_seconds':fetched}
    except urllib.error.HTTPError as error:
        return dict(status='blocked' if error.code in (401,403,429) else 'failed',
                    reason='media-http-error',http_status=error.code,stage=stage)
    except (OSError,ValueError,KeyError) as error:
        return dict(status='unverified',reason=type(error).__name__,stage=stage)

def boxes(data):
    names=[];offset=0
    while offset+8<=len(data):
        size=int.from_bytes(data[offset:offset+4],'big');kind=data[offset+4:offset+8]
        if kind not in [b'ftyp',b'moov',b'mdat',b'moof',b'styp',b'sidx',b'free',b'skip',b'wide',b'prft',b'emsg']:break
        names.append(kind.decode())
        if size<8 or size>len(data)-offset:break
        offset+=size
    return names

def probe_ranged_hls(body,base,headers):
    try:
        initialization=None;pending=None;segment=None
        for line in body.splitlines():
            line=line.strip()
            if line.startswith('#EXT-X-MAP:'):
                a=attrs(line);start,length=byte_range(a.get('BYTERANGE'))
                if length>LIMIT:raise ValueError('initialization-too-large')
                initialization=(urllib.parse.urljoin(base,a['URI']),start,length)
            elif line.startswith('#EXT-X-BYTERANGE:'):pending=line.partition(':')[2]
            elif line and not line.startswith('#'):
                start,length=byte_range(pending);segment=(urllib.parse.urljoin(base,line),start,length);break
        if not initialization or not segment:raise ValueError('byte-range-layout-unverified')
        init=read_range(initialization[0],headers,*initialization[1:]);fragment=read_range(segment[0],headers,*segment[1:])
        encrypted=bool(re.search(r'^#EXT-X-KEY:.*METHOD=(?!NONE\b)',body,re.M))
        result=dict(ok=True,byte_range=True,initialization_bytes=len(init),sample_bytes=len(fragment),codec_checked=False)
        if encrypted:return {**result,'encrypted':True}
        ib,sb=boxes(init),boxes(fragment)
        if not any(x in ib for x in ['ftyp','moov']) or not any(x in sb for x in ['moof','mdat','styp','sidx']):raise ValueError('not-fmp4-byte-ranges')
        result.update(initialization_boxes=ib,media_boxes=sb)
        executable=shutil.which('ffprobe')
        if executable:
            with tempfile.TemporaryDirectory(prefix='nuvio-range-probe-') as directory:
                media=Path(directory)/'sample.mp4';media.write_bytes(init+fragment)
                proc=subprocess.run([executable,'-v','quiet','-protocol_whitelist','file,pipe','-show_entries',
                    'stream=codec_name,codec_type,profile,width,height,pix_fmt,color_transfer,color_primaries,channels,sample_rate',
                    '-of','json',str(media)],capture_output=True,timeout=8)
                streams=json.loads(proc.stdout or b'{}').get('streams',[])
            if not streams:raise ValueError('fmp4-codec-unverified')
            allowed={'codec_name','codec_type','profile','width','height','pix_fmt','color_transfer','color_primaries','channels','sample_rate'}
            result.update(codec_checked=True,streams=[{k:v for k,v in s.items() if k in allowed} for s in streams])
        return result
    except Exception as error:
        safe={'explicit-byte-range-required','byte-range-too-large','byte-range-not-honored','initialization-too-large','byte-range-layout-unverified','not-fmp4-byte-ranges','fmp4-codec-unverified'}
        return dict(ok=False,byte_range=True,reason=str(error) if isinstance(error,ValueError) and str(error) in safe else type(error).__name__,status=getattr(error,'code',None))
