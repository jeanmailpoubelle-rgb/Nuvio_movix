/* Shared host protocols adapted from Nuvio_frembed ace5453 / CloudStream.
 * SPDX-License-Identifier: GPL-3.0-only. See THIRD_PARTY_NOTICES.md.
 * Fetch public data only: no player eval, DOM, challenge solving or timers. */
var HOST_NAMES = { vidzy: 'Vidzy', lulu: 'LuluStream', voe: 'Voe', dood: 'Dood', uqload: 'Uqload', vidmoly: 'Vidmoly', streamwish: 'StreamWish', mixdrop: 'MixDrop', vidara: 'Vidara', seek: 'SeekStreaming', dropload: 'Dropload', sharecloudy: 'ShareCloudy', ansembed: 'ANSEmbed', smoothpre: 'Smoothpre', sendvid: 'Sendvid' };
function hostFamily(url, label) {
    if (isVidzyEmbed(url)) return 'vidzy';
    if (isLuluEmbed(url)) return 'lulu';
    var found = '';
    Object.keys(ENDPOINTS.hosts).some(function (family) {
        if (!matchesHost(url, ENDPOINTS.hosts[family])) return false;
        found = family; return true;
    });
    if (found) return found;
    // Frembed's stable redirects identify some rotating mirrors by host label.
    var hint = String(label || '').toLowerCase().replace(/[^a-z0-9]/g, '');
    return Object.keys(HOST_NAMES).filter(function (key) { return hint === key || hint === HOST_NAMES[key].toLowerCase(); })[0] || '';
}
function uqloadPromotionalAsset(url) {
    return /^https?:\/\/[^/?#]+\/static\/hero\.mp4(?:[?#]|$)/i.test(String(url || ''));
}
function supportsHost(url, label) { return !!(formatOf(url) || hostFamily(url, label)); }
function isVoePage(html) {
    // Rotating aliases also use "Watch filename - VOE | ..." titles. Match
    // the host's branding, not a bare VOE mention inside the upload filename.
    var title = html.match(/<title\b[^>]*>([^<]{1,1024})<\/title>/i);
    return !!title && /(?:^\s*VOE\b|[-–—|]\s*VOE\s*(?:[|–—-]|$))/i.test(decodeHtml(title[1]));
}
function mediaFormat(url, hint) {
    hint = String(hint || '').toLowerCase();
    var format = /mpegurl|m3u8|^hls$/.test(hint) ? 'm3u8' : /dash|mpd/.test(hint) ? 'mpd' : /mp4/.test(hint) ? 'mp4' : '';
    if (/\/master\.txt(?:[?#]|$)/i.test(url)) format = 'm3u8';
    return formatOf(url, format);
}
function playerArrays(text, key) {
    var pattern = new RegExp('["\x27]?' + key + '["\x27]?\\s*[:=]\\s*\\[', 'gi'), result = [], match;
    while ((match = pattern.exec(text)) && result.length < 16) {
        var start = pattern.lastIndex, quote = '', escaped = false, depth = 1, end = start;
        for (; end < text.length && end - start < 200000 && depth; end++) {
            var c = text.charAt(end);
            if (escaped) { escaped = false; continue; }
            if (c === '\\') { escaped = true; continue; }
            if (quote) { if (c === quote) quote = ''; }
            else if (c === '"' || c === "'") quote = c;
            else if (c === '[') depth++;
            else if (c === ']') depth--;
        }
        if (!depth) result.push(text.slice(start, end - 1));
    }
    return result;
}
function playerRecords(array) {
    var objects = array.match(/\{[^{}]{0,8000}\}/g);
    if (!objects) {
        var quoted = array.match(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g) || [];
        return quoted.map(function (text) { return { file: unpackString(text.slice(1, -1)) }; });
    }
    return objects.map(function (object) {
        var fields = {}, pattern = /["']?([a-zA-Z_][a-zA-Z0-9_]*)["']?\s*:\s*(["'])((?:\\.|(?!\2)[\s\S])*?)\2/g, match;
        while ((match = pattern.exec(object))) fields[match[1]] = unpackString(match[3]);
        return fields;
    });
}
function jwSources(page, headers) {
    var text = page.body + '\n' + unpackPlayer(page.body), tracks = [], result = [];
    playerArrays(text, 'tracks').forEach(function (array) { tracks = tracks.concat(playerRecords(array)); });
    playerArrays(text, 'sources').forEach(function (array) {
        playerRecords(array).forEach(function (item) {
            var url = asUrl(item.file || item.src, page.url, false);
            if (url) result.push({ url: url, format: mediaFormat(url, item.type), quality: item.label, headers: headers, subtitles: tracks });
        });
    });
    // Some JWPlayer pages reference literal configuration fields rather than
    // embedding the URL in the sources array (file: player.hls1, etc.). Read
    // only referenced literal objects, without running their player scripts.
    var refs = /\bfile\s*:\s*(\w+)\.(?:file|hls\d*|mp4)/g, ref;
    while ((ref = refs.exec(text))) {
        var escaped = ref[1].replace(/[$]/g, '\\$');
        var object = new RegExp('\\b' + escaped + '\\s*=\\s*(\\{[^{}]{0,16000}\\})').exec(text);
        if (!object) continue;
        playerRecords(object[1]).forEach(function (fields) {
            Object.keys(fields).forEach(function (key) {
                if (!/^(?:file|hls\d*|mp4)$/.test(key)) return;
                var url = asUrl(fields[key], page.url, false), format = mediaFormat(url || '', /^hls/.test(key) ? 'hls' : key);
                if (url && format) result.push({ url: url, format: format, headers: headers, subtitles: tracks });
            });
        });
    }
    if (!result.length) {
        var url = staticSource(text, page.url);
        if (url) result.push({ url: url, headers: headers, subtitles: tracks });
    }
    if (!result.length) {
        (page.body.match(/<(?:video|source|meta)\b[^>]*>/gi) || []).forEach(function (tag) {
            var attrs = {}, fields = /\b([a-z][a-z0-9:_-]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))/gi, field;
            while ((field = fields.exec(tag))) attrs[field[1].toLowerCase()] = decodeHtml(field[2] || field[3] || field[4] || '');
            var raw = /^<meta\b/i.test(tag) ? attrs.property === 'og:video:secure_url' ? attrs.content : '' : attrs.src;
            var direct = raw && asUrl(raw, page.url, false), format = direct && mediaFormat(direct, attrs.type);
            if (direct && format) result.push({ url: direct, format: format, headers: headers, subtitles: tracks });
        });
    }
    return result;
}
function voeSources(page, ctx, referer) {
    var redirect = page.body.match(/window\.location\.href\s*=\s*['"]([^'"]+)['"]/);
    var next = redirect && asUrl(redirect[1], page.url, false);
    return (next ? request(next, referer, 'Voe redirect', ctx) : Promise.resolve(page)).then(function (response) {
        var block = response.body.match(/<script\b[^>]*type\s*=\s*["']application\/json["'][^>]*>([\s\S]*?)<\/script>/i);
        if (!block) return [];
        var payload = JSON.parse(block[1]);
        if (!Array.isArray(payload) || typeof payload[0] !== 'string') return [];
        var rotated = payload[0].replace(/[a-zA-Z]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) + (c.toLowerCase() <= 'm' ? 13 : -13)); });
        var binary = decodeBase64(rotated.replace(/@\$|\^\^|~@|%\?|\*~|!!|#&|_/g, '')), shifted = '';
        for (var i = binary.length - 1; i >= 0; i--) shifted += String.fromCharCode(binary.charCodeAt(i) - 3);
        var data = JSON.parse(decodeBase64(shifted)), root = origin(response.url);
        return [
            { url: data.source, format: 'm3u8', headers: { Referer: root + '/', Origin: root } },
            { url: data.direct_access_url, format: 'mp4', headers: { Referer: page.url } },
        ];
    });
}
function doodSources(page, ctx) {
    var normalized = /\/d\//.test(page.url) ? request(page.url.replace('/d/', '/e/'), page.url, 'Dood player', ctx) : Promise.resolve(page);
    return normalized.then(function (response) {
        var match = response.body.match(/\/pass_md5\/[^'"\s<>]+/);
        if (!match) {
            if (/turnstile|captcha/i.test(response.body)) event('host-unavailable', { family: 'Dood', reason: 'challenge-required' });
            return [];
        }
        var endpoint = asUrl(match[0], response.url, false);
        return request(endpoint, response.url, 'Dood source', ctx).then(function (resolved) {
            var prefix = resolved.body.trim();
            if (!asUrl(prefix, '') || !/^https?:\/\/\S+$/.test(prefix)) return [];
            var alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789', suffix = '';
            for (var i = 0; i < 10; i++) suffix += alphabet.charAt(Math.floor(Math.random() * alphabet.length));
            return [{ url: prefix + suffix + '?token=' + endpoint.slice(endpoint.lastIndexOf('/') + 1), format: 'mp4', _doodToken: endpoint.slice(endpoint.lastIndexOf('/') + 1), headers: { Referer: origin(response.url) + '/' } }];
        });
    });
}
function mixdropSources(page) {
    var match = (page.body + '\n' + unpackPlayer(page.body)).match(/\bwurl\s*=\s*(["'])((?:\\.|(?!\1)[\s\S])*?)\1/);
    return match ? [{ url: asUrl(unpackString(match[2]), page.url, false), format: 'mp4', headers: { Referer: page.url } }] : [];
}
function hostSources(page, family, ctx, referer) {
    if (family === 'voe') return voeSources(page, ctx, referer);
    if (family === 'dood') return doodSources(page, ctx);
    if (family === 'vidara') {
        var code = page.url.match(/\/e\/([a-z0-9_-]+)(?:[?#]|$)/i);
        if (!code) return Promise.resolve([]);
        var root = origin(page.url);
        // Empty optional codecs selects the site's AVC fallback. Do not claim
        // AV1/HEVC support that the JS host cannot query from the device.
        return requestJson(root + '/api/stream', page.url, 'Vidara source', ctx,
            { Origin: root, 'Content-Type': 'application/json' }, { method: 'POST', body: JSON.stringify({ filecode: code[1], device: 'web', codecs: [] }) }).then(function (data) {
            if (data.error) return [];
            return [{ url: data.streaming_url, format: 'm3u8', headers: { Referer: root + '/', Origin: root },
                subtitles: (Array.isArray(data.subtitles) ? data.subtitles : []).filter(function (track) { return track && track.type === 0; }) }];
        });
    }
    if (family === 'vidmoly' && /\/w\//.test(page.url)) {
        var target = page.url.replace(/\/w\/([^/?#]+)/, '/embed-$1.html');
        return request(target, referer, 'Vidmoly player', ctx, { 'Sec-Fetch-Dest': 'iframe' }).then(function (response) { return jwSources(response, { Referer: origin(response.url) + '/' }); });
    }
    if (family === 'mixdrop') {
        if (/\/f\//.test(page.url)) return request(page.url.replace('/f/', '/e/'), referer, 'MixDrop player', ctx).then(mixdropSources);
        return Promise.resolve(mixdropSources(page));
    }
    if (family === 'vidzy') {
        var media = vidzySource(page.body, page.url) || staticSource(page.body, page.url);
        return Promise.resolve(media ? [{ url: media }] : []);
    }
    var headers = /^(?:uqload|vidmoly|streamwish|sharecloudy)$/.test(family) ? { Referer: origin(page.url) + '/' } : {};
    if (family === 'streamwish' || family === 'sharecloudy') headers.Origin = origin(page.url);
    return Promise.resolve(jwSources(page, headers));
}
function resolveHost(link, referer, ctx, owner) {
    var url = asUrl(link.url, referer, link.preserveUrl ? false : undefined);
    if (!url) return Promise.resolve([]);
    var initial = hostFamily(url, link.server), display = owner ? owner + ' / ' : '';
    if (link.validateMedia) {
        if (initial === 'vidmoly') url = url.replace(/\/w\/([^/?#]+)/, '/embed-$1.html');
        if (initial === 'streamwish') url = url.replace(/\/(?:e|f)\//, '/');
        if (initial === 'smoothpre') url = url.replace(/\/(?:d|download|file|f)\//, '/v/');
    }
    if (initial === 'uqload' && matchesHost(url, ENDPOINTS.hosts.uqload) && uqloadPromotionalAsset(url)) {
        event('host-unavailable', { family: 'Uqload', reason: 'promotional-asset' }); return Promise.resolve([]);
    }
    var label = display + (HOST_NAMES[initial] || link.server || 'Direct');
    var direct = stream(Object.assign({}, link, { url: url, name: link.server || label, format: mediaFormat(url, link.format) }), referer, link.subtitleBase || referer, label);
    if (direct) return Promise.resolve([direct]);
    ctx.hostResults = ctx.hostResults || {};
    var key = JSON.stringify([url, referer, mergeHeaders({}, link.headers)]);
    if (!ctx.hostResults[key]) ctx.hostResults[key] = (initial === 'seek' ? seekSources(url, ctx).then(function (items) {
        return { body: '', url: url, seekItems: items };
    }) : request(url, referer, 'Embed', ctx, link.validateMedia ? { 'Sec-Fetch-Dest': 'iframe' } : {})).then(function (page) {
        function redirect(current, depth) {
            if (!link.validateMedia || !/<title[^>]*>[^<]*Redirect/i.test(current.body)) return Promise.resolve(current);
            var target = current.body.match(/(?:window\.)?location\.href\s*=\s*(["'])(.*?)\1/);
            var next = target && asUrl(unpackString(target[2]), current.url, false);
            if (!next) return Promise.resolve(current);
            if (next === current.url || depth >= 2) return Promise.reject(new Error('Embed redirect loop'));
            return request(next, referer, 'Embed redirect', ctx).then(function (response) { return redirect(response, depth + 1); });
        }
        return redirect(page, 0);
    }).then(function (page) {
        var family = hostFamily(page.url, link.server) || initial || (isVoePage(page.body) ? 'voe' : '');
        // Deleted Uqload embeds can redirect to the marketing homepage. Its
        // HTML video is a promotional clip, never the requested media. No binary
        // probe or duration threshold: this also works on TV's text-only bridge.
        if (family === 'uqload' && (page.url === origin(page.url) || page.url === origin(page.url) + '/') && /\/static\/hero\.mp4(?:[?"'\s<]|$)/i.test(page.body)) {
            event('host-unavailable', { family: 'Uqload', reason: 'promotional-homepage' }); return [];
        }
        var contentType = page.headers && typeof page.headers.get === 'function' ? page.headers.get('content-type') : '';
        var redirectedFormat = mediaFormat(page.url, contentType);
        var sources = page.seekItems ? Promise.resolve(page.seekItems) : redirectedFormat ? Promise.resolve([{ url: page.url, format: redirectedFormat, headers: { Referer: referer } }]) : hostSources(page, family, ctx, referer);
        return sources.then(function (items) {
            if (family === 'uqload') items = items.filter(function (item) {
                if (!uqloadPromotionalAsset(item.url) || origin(item.url) !== origin(page.url)) return true;
                event('host-unavailable', { family: 'Uqload', reason: 'promotional-asset' }); return false;
            });
            var title = page.body.match(/(?:metaTitle|title)\s*[:=]\s*"([^"\n]{1,512}\.(?:mp4|mkv))"/i) || page.body.match(/<title[^>]*>([^<]{1,512})<\/title>/i);
            var prefix = display + (HOST_NAMES[family] || link.server || 'Direct');
            var result = items.map(function (item) {
                var playback = link.hostHeaders === 'embed' ? { Referer: page.url, Origin: origin(page.url) } : {};
                var source = Object.assign({}, link, item, { name: title ? decodeHtml(title[1]) : prefix, uploadTitle: !!title, preserveUrl: true, headers: mergeHeaders(mergeHeaders(link.headers, item.headers), playback) });
                source.subtitles = normalizeSubtitles(link.subtitles, link.subtitleBase || referer, source.headers, link.preserveUrl).concat(item.subtitles || []);
                var output = stream(source, page.url, page.url, prefix);
                if (output) {
                    Object.defineProperty(output, '_hostFamily', { value: family });
                    if (family === 'seek' && item.seekStartupCheck) Object.defineProperty(output, '_seekStartupCheck', { value: true });
                    if (family === 'voe' && owner === 'Frembed' && output.format === 'mp4' && output.quality) {
                        // Frembed advertises the upload quality; VOE can serve a lower MP4 transcode.
                        event('quality-hint', { host: origin(page.url), ignored: output.quality, evidence: 'unverified-frembed-voe-mp4' });
                        delete output.quality;
                        output.name = streamName(prefix, '', output.language);
                    }
                    if (family === 'dood' && output.format === 'mp4') {
                        // Upload names/catalogues describe the original release,
                        // not necessarily Dood's served transcode. No MP4 probe.
                        if (output.quality) event('quality-hint', { host: origin(page.url), ignored: output.quality, evidence: 'unverified-dood-upload-or-catalogue' });
                        delete output.quality;
                        output.name = streamName(prefix, '', output.language);
                        var upload = page.url.match(/^https:\/\/[^/?#]+\/(?:e|d)\/([a-zA-Z0-9_-]+)\/?(?:[?#]|$)/);
                        if (upload && item._doodToken && hostFamily(page.url) === 'dood') {
                            Object.defineProperty(output, '_doodUpload', { value: JSON.stringify([origin(page.url), upload[1], item._doodToken]) });
                        }
                    }
                    var tracks = htmlSubtitles(page.body + '\n' + unpackPlayer(page.body), page.url, output.headers);
                    tracks = normalizeSubtitles((output.subtitles || []).concat(tracks), page.url, output.headers);
                    if (tracks.length) output.subtitles = tracks;
                    if (redirectedFormat) primeHlsMetadata(output, page, ctx);
                }
                return output;
            });
            event('host-result', { family: family || 'static', host: origin(page.url), sources: result.filter(Boolean).length });
            if (!result.filter(Boolean).length && family !== 'dood' && /captcha|challenges\.cloudflare\.com\/turnstile/i.test(page.body)) event('host-unavailable', { family: HOST_NAMES[family] || family || 'unknown', reason: 'challenge-required' });
            if (!result.filter(Boolean).length) log('Embed: no supported public media source');
            return family === 'sendvid' ? validateHostMedia(unique(result), ctx) : unique(result);
        });
    }).catch(function (error) { log(message(error)); return []; });
    return ctx.hostResults[key];
}
function resolveLinks(links, referer, ctx, owner) {
    return selectLinks(links, referer, ctx, owner, { allowGeneric: true });
}
