package com.educationalgam.quest.navigation

object Routes {
    const val WELCOME = "welcome"
    const val HOME = "home"
    const val LEVELS = "levels"
    const val PLAY = "play/{levelId}"
    const val TTT_AI = "ttt_ai"
    const val TTT_2P = "ttt_2p"
    fun play(id: Int) = "play/$id"
}
