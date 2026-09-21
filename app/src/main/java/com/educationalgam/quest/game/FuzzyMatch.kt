package com.educationalgam.quest.game

object FuzzyMatch {
    fun normalize(s: String): String =
        s.lowercase()
            .replace(Regex("[^a-z0-9\\s]"), "")
            .replace(Regex("\\s+"), " ")
            .trim()

    fun isClose(answer: String, expected: String, maxDistance: Int = 2): Boolean {
        val a = normalize(answer)
        val e = normalize(expected)
        if (a == e) return true
        if (a.isEmpty()) return false
        // Allow common variants
        val aliases = mapOf(
            "new york" to listOf("nyc", "new york city"),
            "washington" to listOf("washington dc", "dc", "washington d c"),
            "los angeles" to listOf("la", "l a"),
            "san francisco" to listOf("sf", "san fran"),
            "mcdonalds" to listOf("mcdonald's", "mc donalds"),
            "coca cola" to listOf("coke", "coca-cola"),
            "saint paul" to listOf("st paul", "st. paul")
        )
        aliases[e]?.forEach { if (normalize(it) == a) return true }
        aliases.forEach { (k, vs) ->
            if (normalize(k) == e || vs.any { normalize(it) == e }) {
                if (normalize(k) == a || vs.any { normalize(it) == a }) return true
            }
        }
        return levenshtein(a, e) <= maxDistance.coerceAtLeast(if (e.length >= 8) 2 else 1)
    }

    fun levenshtein(a: String, b: String): Int {
        if (a == b) return 0
        if (a.isEmpty()) return b.length
        if (b.isEmpty()) return a.length
        val prev = IntArray(b.length + 1) { it }
        val cur = IntArray(b.length + 1)
        for (i in a.indices) {
            cur[0] = i + 1
            for (j in b.indices) {
                val cost = if (a[i] == b[j]) 0 else 1
                cur[j + 1] = minOf(cur[j] + 1, prev[j + 1] + 1, prev[j] + cost)
            }
            for (j in prev.indices) prev[j] = cur[j]
        }
        return prev[b.length]
    }
}
