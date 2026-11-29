package local.animesama.host

import org.json.JSONObject
import org.junit.Test
import java.io.File
import kotlin.test.*

class SourceDomainsTest {
    private val schema get() = JSONObject(File("../../../config/source-domains.json").readText())
    @Test fun resettingDomainsPreservesBothManifestsKeyAdapterAndAllNonDomainOptions() {
        for (family in listOf("anime-sama", "sources-fr", "sources-en")) {
            val options = JSONObject().put("aiometadataSavedManifestUrl", "https://aio.example/private/manifest.json")
                .put("xperienceManifestUrl", "https://xp.example/private/manifest.json").put("tmdbKey", "PRIVATE_FIXTURE")
                .put("inputMetadataAdapter", "xperience").put("inputMetadataProvider", "tvdb").put("version", "vostfr")
                .put("sourceMap", "PRESERVE").put("arbitraryFutureSetting", true)
            SourceDomains.fields(schema, family).forEach { options.put(it.getString("key"), "https://custom.example") }
            val original = options.toString(); val reset = SourceDomains.edit(options, schema, family, emptyMap(), true, true)
            for (key in listOf("aiometadataSavedManifestUrl", "xperienceManifestUrl", "tmdbKey", "inputMetadataAdapter", "inputMetadataProvider", "version", "sourceMap", "arbitraryFutureSetting")) assertEquals(options.get(key), reset.get(key))
            SourceDomains.fields(schema, family).forEach { assertFalse(reset.has(it.getString("key"))) }
            assertEquals(original, options.toString()); assertTrue(reset.getBoolean("sourceDomainsDefault"))
        }
    }
    @Test fun editingOnlyDomainsLeavesTheInputIntactAndChecksOriginOrApiPath() {
        val before = JSONObject().put("xperienceManifestUrl", "KEEP").put("frembedBaseUrl", "https://old.example")
        val edited = SourceDomains.edit(before, schema, "sources-fr", mapOf("frembedBaseUrl" to " https://New.Example/ ", "directApiBase" to "https://api.example/api/v1"), false, false)
        assertEquals("https://new.example", edited.getString("frembedBaseUrl"));assertEquals("https://api.example/api/v1",edited.getString("directApiBase"))
        assertEquals("KEEP", edited.getString("xperienceManifestUrl"));assertEquals("https://old.example", before.getString("frembedBaseUrl"))
        for (bad in listOf("http://site.example", "https://user:SECRET@site.example", "https://site.example/path", "https://site.example?key=SECRET", "https://127.0.0.1", "https://site.example:443")) assertFails { SourceDomains.normalize(bad, false) }
        assertFails { SourceDomains.normalize("https://api.example/../api", true) }
    }
}
