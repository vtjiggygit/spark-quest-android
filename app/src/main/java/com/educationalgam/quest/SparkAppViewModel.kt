package com.educationalgam.quest

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.educationalgam.quest.data.AssetRepository
import com.educationalgam.quest.data.PlayerProgress
import com.educationalgam.quest.data.ProgressStore
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

class SparkAppViewModel(app: Application) : AndroidViewModel(app) {
    val repo = AssetRepository(app)
    private val store = ProgressStore(app)

    val progress: StateFlow<PlayerProgress> = store.progress.stateIn(
        viewModelScope,
        SharingStarted.Eagerly,
        PlayerProgress()
    )

    fun saveName(name: String) = viewModelScope.launch { store.setName(name) }

    fun useHint() = viewModelScope.launch {
        store.updateProgress { it.copy(score = (it.score - 5).coerceAtLeast(0), hintsUsed = it.hintsUsed + 1) }
    }

    fun useSkip() = viewModelScope.launch {
        store.updateProgress { it.copy(score = (it.score - 15).coerceAtLeast(0), skipsUsed = it.skipsUsed + 1) }
    }

    fun completeLevel(levelId: Int, pointsEarned: Int) = viewModelScope.launch {
        val next = (repo.levels.firstOrNull { it.id > levelId }?.id) ?: (levelId + 1)
        store.completeLevel(levelId, next, pointsEarned.coerceAtLeast(0))
    }

    fun addScore(pts: Int) = viewModelScope.launch { store.addScore(pts) }
}
