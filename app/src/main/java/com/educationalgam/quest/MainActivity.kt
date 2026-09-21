package com.educationalgam.quest

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.Surface
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument
import com.educationalgam.quest.navigation.Routes
import com.educationalgam.quest.ui.screens.*
import com.educationalgam.quest.ui.theme.BlushBg
import com.educationalgam.quest.ui.theme.SparkQuestTheme

class MainActivity : ComponentActivity() {
    private val vm: SparkAppViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            SparkQuestTheme {
                Surface(Modifier.fillMaxSize(), color = BlushBg) {
                    SparkNav(vm)
                }
            }
        }
    }
}

@Composable
fun SparkNav(vm: SparkAppViewModel = viewModel()) {
    val progress by vm.progress.collectAsState()
    val nav = rememberNavController()

    NavHost(navController = nav, startDestination = Routes.WELCOME) {
        composable(Routes.WELCOME) {
            LaunchedEffect(progress.playerName) {
                if (progress.playerName.isNotBlank()) {
                    nav.navigate(Routes.HOME) {
                        popUpTo(Routes.WELCOME) { inclusive = true }
                    }
                }
            }
            if (progress.playerName.isBlank()) {
                WelcomeScreen { name ->
                    vm.saveName(name)
                    nav.navigate(Routes.HOME) {
                        popUpTo(Routes.WELCOME) { inclusive = true }
                    }
                }
            }
        }
        composable(Routes.HOME) {
            HomeScreen(
                progress = progress,
                totalLevels = vm.repo.levels.size,
                onPlay = {
                    val id = progress.currentLevelId.coerceIn(1, vm.repo.levels.maxOf { it.id })
                    nav.navigate(Routes.play(id))
                },
                onLevels = { nav.navigate(Routes.LEVELS) },
                onTtt = { nav.navigate(Routes.TTT_AI) },
                onTtt2p = { nav.navigate(Routes.TTT_2P) }
            )
        }
        composable(Routes.LEVELS) {
            LevelMapScreen(
                levels = vm.repo.levels,
                progress = progress,
                onBack = { nav.popBackStack() },
                onSelect = { id -> nav.navigate(Routes.play(id)) }
            )
        }
        composable(
            Routes.PLAY,
            arguments = listOf(navArgument("levelId") { type = NavType.IntType })
        ) { entry ->
            val id = entry.arguments?.getInt("levelId") ?: 1
            val level = vm.repo.levels.firstOrNull { it.id == id } ?: vm.repo.levels.first()
            PlayScreen(
                level = level,
                repo = vm.repo,
                score = progress.score,
                onBack = { nav.popBackStack() },
                onHint = { vm.useHint() },
                onSkip = { vm.useSkip() },
                onComplete = { pts ->
                    vm.completeLevel(level.id, pts)
                    nav.popBackStack()
                }
            )
        }
        composable(Routes.TTT_AI) {
            TicTacToeScreen(
                score = progress.score,
                vsAi = true,
                onBack = { nav.popBackStack() },
                onWin = {
                    vm.addScore(15)
                    nav.popBackStack()
                }
            )
        }
        composable(Routes.TTT_2P) {
            TicTacToeScreen(
                score = progress.score,
                vsAi = false,
                onBack = { nav.popBackStack() },
                onWin = {
                    vm.addScore(10)
                    nav.popBackStack()
                }
            )
        }
    }
}
