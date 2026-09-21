package com.educationalgam.quest.data

data class Logo(
    val id: String,
    val name: String,
    val category: String,
    val primaryColor: String,
    val secondaryColor: String,
    val monogram: String
)

data class StateCapital(
    val id: String,
    val state: String,
    val capital: String
)

data class UsaCity(
    val id: String,
    val name: String,
    val state: String,
    val population: Int
)

data class WorldCity(
    val id: String,
    val name: String,
    val country: String,
    val fact: String
)

data class TravelCity(
    val id: String,
    val name: String,
    val country: String,
    val nickname: String,
    val funFact: String,
    val landmarks: List<String>,
    val food: List<String>,
    val tip: String
)

data class LevelDef(
    val id: Int,
    val title: String,
    val type: String,
    val difficulty: Int,
    val points: Int,
    val payload: Map<String, Any?> = emptyMap()
)

data class PlayerProgress(
    val playerName: String = "",
    val score: Int = 0,
    val completedLevels: Set<Int> = emptySet(),
    val currentLevelId: Int = 1,
    val hintsUsed: Int = 0,
    val skipsUsed: Int = 0
)

enum class LevelType {
    MATH, CAPITAL, USA_CITY, WORLD_FACT, TRAVEL, LOGO, GEOMETRY, MATCH, JIGSAW, TICTACTOE_AI, TICTACTOE_2P;

    companion object {
        fun from(s: String): LevelType = entries.firstOrNull { it.name == s } ?: MATH
    }
}

data class QuestionResult(
    val correct: Boolean,
    val message: String,
    val pointsDelta: Int
)
