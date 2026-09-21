package com.educationalgam.quest.game

enum class Cell { EMPTY, X, O }
enum class TttResult { ONGOING, X_WIN, O_WIN, DRAW }

class TicTacToeGame {
    val board = Array(3) { Array(3) { Cell.EMPTY } }
    var current = Cell.X
        private set

    fun place(r: Int, c: Int): Boolean {
        if (board[r][c] != Cell.EMPTY || winner() != TttResult.ONGOING) return false
        board[r][c] = current
        current = if (current == Cell.X) Cell.O else Cell.X
        return true
    }

    fun winner(): TttResult {
        val lines = listOf(
            listOf(0 to 0, 0 to 1, 0 to 2),
            listOf(1 to 0, 1 to 1, 1 to 2),
            listOf(2 to 0, 2 to 1, 2 to 2),
            listOf(0 to 0, 1 to 0, 2 to 0),
            listOf(0 to 1, 1 to 1, 2 to 1),
            listOf(0 to 2, 1 to 2, 2 to 2),
            listOf(0 to 0, 1 to 1, 2 to 2),
            listOf(0 to 2, 1 to 1, 2 to 0)
        )
        for (line in lines) {
            val cells = line.map { (r, c) -> board[r][c] }
            if (cells.all { it == Cell.X }) return TttResult.X_WIN
            if (cells.all { it == Cell.O }) return TttResult.O_WIN
        }
        return if (board.all { row -> row.all { it != Cell.EMPTY } }) TttResult.DRAW else TttResult.ONGOING
    }

    /** Simple AI: win > block > center > corner > side */
    fun aiMove() {
        if (winner() != TttResult.ONGOING || current != Cell.O) return
        findWinningMove(Cell.O)?.let { (r, c) -> place(r, c); return }
        findWinningMove(Cell.X)?.let { (r, c) -> place(r, c); return }
        if (board[1][1] == Cell.EMPTY) { place(1, 1); return }
        val corners = listOf(0 to 0, 0 to 2, 2 to 0, 2 to 2).filter { board[it.first][it.second] == Cell.EMPTY }
        if (corners.isNotEmpty()) { val (r, c) = corners.random(); place(r, c); return }
        val sides = listOf(0 to 1, 1 to 0, 1 to 2, 2 to 1).filter { board[it.first][it.second] == Cell.EMPTY }
        if (sides.isNotEmpty()) { val (r, c) = sides.random(); place(r, c) }
    }

    private fun findWinningMove(who: Cell): Pair<Int, Int>? {
        for (r in 0..2) for (c in 0..2) {
            if (board[r][c] == Cell.EMPTY) {
                board[r][c] = who
                val win = when (who) {
                    Cell.X -> winner() == TttResult.X_WIN
                    Cell.O -> winner() == TttResult.O_WIN
                    else -> false
                }
                board[r][c] = Cell.EMPTY
                if (win) return r to c
            }
        }
        return null
    }

    fun reset() {
        for (r in 0..2) for (c in 0..2) board[r][c] = Cell.EMPTY
        current = Cell.X
    }
}
