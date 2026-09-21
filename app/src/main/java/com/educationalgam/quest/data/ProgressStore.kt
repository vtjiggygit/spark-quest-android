package com.educationalgam.quest.data

import android.content.Context
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

private val Context.dataStore by preferencesDataStore("spark_quest_progress")

class ProgressStore(private val context: Context) {
    private val nameKey = stringPreferencesKey("player_name")
    private val scoreKey = intPreferencesKey("score")
    private val completedKey = stringPreferencesKey("completed_levels")
    private val currentKey = intPreferencesKey("current_level")
    private val hintsKey = intPreferencesKey("hints_used")
    private val skipsKey = intPreferencesKey("skips_used")

    val progress: Flow<PlayerProgress> = context.dataStore.data.map { prefs ->
        val completed = prefs[completedKey]
            ?.split(",")
            ?.filter { it.isNotBlank() }
            ?.mapNotNull { it.toIntOrNull() }
            ?.toSet()
            ?: emptySet()
        PlayerProgress(
            playerName = prefs[nameKey] ?: "",
            score = prefs[scoreKey] ?: 0,
            completedLevels = completed,
            currentLevelId = prefs[currentKey] ?: 1,
            hintsUsed = prefs[hintsKey] ?: 0,
            skipsUsed = prefs[skipsKey] ?: 0
        )
    }

    suspend fun setName(name: String) {
        context.dataStore.edit { it[nameKey] = name.trim() }
    }

    suspend fun updateProgress(transform: (PlayerProgress) -> PlayerProgress) {
        context.dataStore.edit { prefs ->
            val current = PlayerProgress(
                playerName = prefs[nameKey] ?: "",
                score = prefs[scoreKey] ?: 0,
                completedLevels = prefs[completedKey]
                    ?.split(",")
                    ?.filter { it.isNotBlank() }
                    ?.mapNotNull { it.toIntOrNull() }
                    ?.toSet()
                    ?: emptySet(),
                currentLevelId = prefs[currentKey] ?: 1,
                hintsUsed = prefs[hintsKey] ?: 0,
                skipsUsed = prefs[skipsKey] ?: 0
            )
            val next = transform(current)
            prefs[nameKey] = next.playerName
            prefs[scoreKey] = next.score.coerceAtLeast(0)
            prefs[completedKey] = next.completedLevels.sorted().joinToString(",")
            prefs[currentKey] = next.currentLevelId
            prefs[hintsKey] = next.hintsUsed
            prefs[skipsKey] = next.skipsUsed
        }
    }

    suspend fun addScore(delta: Int) = updateProgress { it.copy(score = (it.score + delta).coerceAtLeast(0)) }

    suspend fun completeLevel(levelId: Int, nextLevelId: Int, points: Int) = updateProgress {
        it.copy(
            score = (it.score + points).coerceAtLeast(0),
            completedLevels = it.completedLevels + levelId,
            currentLevelId = maxOf(it.currentLevelId, nextLevelId)
        )
    }
}
