package com.educationalgam.quest.data

import android.content.Context
import com.google.gson.Gson
import com.google.gson.JsonParser
import com.google.gson.reflect.TypeToken

class AssetRepository(private val context: Context) {
    private val gson = Gson()

    val logos: List<Logo> by lazy { loadList("logos.json") }
    val capitals: List<StateCapital> by lazy { loadList("state_capitals.json") }
    val usaCities: List<UsaCity> by lazy { loadList("usa_cities.json") }
    val worldCities: List<WorldCity> by lazy { loadList("world_cities.json") }
    val travelCities: List<TravelCity> by lazy { loadList("travel_cities.json") }
    val levels: List<LevelDef> by lazy { loadLevels() }

    private inline fun <reified T> loadList(file: String): List<T> {
        val json = context.assets.open(file).bufferedReader().use { it.readText() }
        val type = object : TypeToken<List<T>>() {}.type
        return gson.fromJson(json, type)
    }

    private fun loadLevels(): List<LevelDef> {
        val json = context.assets.open("levels.json").bufferedReader().use { it.readText() }
        val arr = JsonParser.parseString(json).asJsonArray
        return arr.map { el ->
            val o = el.asJsonObject
            val payload = mutableMapOf<String, Any?>()
            o.getAsJsonObject("payload")?.entrySet()?.forEach { (k, v) ->
                payload[k] = when {
                    v.isJsonPrimitive && v.asJsonPrimitive.isNumber -> v.asInt
                    v.isJsonPrimitive && v.asJsonPrimitive.isString -> v.asString
                    else -> v.toString()
                }
            }
            LevelDef(
                id = o.get("id").asInt,
                title = o.get("title").asString,
                type = o.get("type").asString,
                difficulty = o.get("difficulty").asInt,
                points = o.get("points").asInt,
                payload = payload
            )
        }
    }
}
