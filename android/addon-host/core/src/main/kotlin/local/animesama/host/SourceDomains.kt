package local.animesama.host

import org.json.JSONArray
import org.json.JSONObject
import java.net.URI

/** Only these packaged source-domain fields may be cleared; credentials live outside this list. */
object SourceDomains {
    fun fields(schema: JSONObject, family: String): List<JSONObject> = (schema.optJSONArray(family) ?: JSONArray()).let { rows ->
        (0 until rows.length()).map { rows.getJSONObject(it) }
    }
    fun reset(options: JSONObject, schema: JSONObject, family: String): JSONObject = JSONObject(options.toString()).apply {
        fields(schema, family).forEach { remove(it.getString("key")) }
        if (family == "sources-fr") listOf("catalogueMirrors", "yablomMirrors").forEach { remove(it) }
        put("sourceDomainsDefault", true)
    }
    fun normalize(value: String, allowPath: Boolean): String {
        val clean = value.trim().trimEnd('/')
        val uri = try { URI(clean) } catch (_: Exception) { throw IllegalArgumentException("SOURCE_DOMAIN_INVALID") }
        require(uri.scheme.equals("https", ignoreCase = true) && uri.rawUserInfo == null && uri.rawQuery == null && uri.rawFragment == null && uri.port == -1) { "SOURCE_DOMAIN_INVALID" }
        val host = uri.host ?: throw IllegalArgumentException("SOURCE_DOMAIN_INVALID")
        require(host.matches(Regex("[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)+")) && host.any { it.isLetter() }) { "SOURCE_DOMAIN_INVALID" }
        val path = uri.rawPath.orEmpty()
        require(path.isEmpty() || allowPath && path.matches(Regex("/[a-zA-Z0-9._~/-]+")) && path.split('/').none { it == "." || it == ".." }) { "SOURCE_DOMAIN_INVALID" }
        return "https://${host.lowercase()}$path"
    }
    fun edit(options: JSONObject, schema: JSONObject, family: String, values: Map<String, String>, defaults: Boolean, reset: Boolean): JSONObject {
        val result = if (reset) reset(options, schema, family) else JSONObject(options.toString())
        for (row in fields(schema, family)) {
            val key = row.getString("key"); val value = values[key].orEmpty().trim()
            if (value.isBlank()) result.remove(key) else result.put(key, if (defaults) value else normalize(value, row.optBoolean("path")))
        }
        return result.put("sourceDomainsDefault", defaults)
    }
}
