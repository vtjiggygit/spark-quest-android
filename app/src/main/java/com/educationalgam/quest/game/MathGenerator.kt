package com.educationalgam.quest.game

import kotlin.random.Random

data class MathQuestion(
    val prompt: String,
    val answer: String,
    val hint: String,
    val explanation: String
)

object MathGenerator {
    fun generate(topic: String, difficulty: Int, rng: Random = Random.Default): MathQuestion {
        return when (topic) {
            "fractions" -> fractions(difficulty, rng)
            "decimals" -> decimals(difficulty, rng)
            "percentages" -> percentages(difficulty, rng)
            "ratios" -> ratios(difficulty, rng)
            "area" -> area(difficulty, rng)
            "perimeter" -> perimeter(difficulty, rng)
            "order" -> orderOfOps(difficulty, rng)
            "word" -> wordProblem(difficulty, rng)
            else -> mixed(difficulty, rng)
        }
    }

    private fun mixed(d: Int, rng: Random): MathQuestion {
        return when (rng.nextInt(5)) {
            0 -> addSub(d, rng)
            1 -> multiply(d, rng)
            2 -> divide(d, rng)
            3 -> orderOfOps(d, rng)
            else -> wordProblem(d, rng)
        }
    }

    private fun addSub(d: Int, rng: Random): MathQuestion {
        val max = 20 * d + 10
        val a = rng.nextInt(5, max)
        val b = rng.nextInt(5, max)
        return if (rng.nextBoolean()) {
            MathQuestion("$a + $b = ?", "${a + b}", "Add the ones, then the tens.", "$a + $b = ${a + b}")
        } else {
            val big = maxOf(a, b); val small = minOf(a, b)
            MathQuestion("$big − $small = ?", "${big - small}", "Subtract carefully.", "$big − $small = ${big - small}")
        }
    }

    private fun multiply(d: Int, rng: Random): MathQuestion {
        val a = rng.nextInt(2, 5 + d * 3)
        val b = rng.nextInt(2, 10 + d)
        MathQuestion("$a × $b = ?", "${a * b}", "Think of $a groups of $b.", "$a × $b = ${a * b}").let { return it }
    }

    private fun divide(d: Int, rng: Random): MathQuestion {
        val b = rng.nextInt(2, 9 + d)
        val q = rng.nextInt(2, 8 + d)
        val a = b * q
        return MathQuestion("$a ÷ $b = ?", "$q", "How many groups of $b fit into $a?", "$a ÷ $b = $q")
    }

    private fun fractions(d: Int, rng: Random): MathQuestion {
        val den = rng.nextInt(2, 6 + d)
        val n1 = rng.nextInt(1, den)
        val n2 = rng.nextInt(1, den - n1 + 1).coerceAtLeast(1)
        val sum = n1 + n2
        return if (sum < den) {
            MathQuestion("What is $n1/$den + $n2/$den? (as a fraction like a/b)", "$sum/$den",
                "Same denominator — just add numerators!", "$n1/$den + $n2/$den = $sum/$den")
        } else {
            MathQuestion("What is $n1/$den as a decimal rounded to 2 places?",
                String.format("%.2f", n1.toDouble() / den),
                "Divide $n1 by $den.", "$n1 ÷ $den ≈ ${String.format("%.2f", n1.toDouble() / den)}")
        }
    }

    private fun decimals(d: Int, rng: Random): MathQuestion {
        val a = rng.nextInt(10, 50 * d) / 10.0
        val b = rng.nextInt(10, 50 * d) / 10.0
        val sum = Math.round((a + b) * 10) / 10.0
        return MathQuestion("${trim(a)} + ${trim(b)} = ?", trim(sum), "Line up the decimal points.", "${trim(a)} + ${trim(b)} = ${trim(sum)}")
    }

    private fun percentages(d: Int, rng: Random): MathQuestion {
        val pct = listOf(10, 20, 25, 50, 75).random(rng)
        val whole = rng.nextInt(2, 5 + d) * 20
        val ans = whole * pct / 100
        return MathQuestion("What is $pct% of $whole?", "$ans", "$pct% means $pct out of 100.", "$pct% of $whole = $ans")
    }

    private fun ratios(d: Int, rng: Random): MathQuestion {
        val a = rng.nextInt(1, 4 + d)
        val b = rng.nextInt(1, 4 + d)
        val k = rng.nextInt(2, 5)
        return MathQuestion("If the ratio is $a:$b, what is ${a * k}:? (the second number)", "${b * k}",
            "Multiply both parts by $k.", "$a:$b = ${a * k}:${b * k}")
    }

    private fun area(d: Int, rng: Random): MathQuestion {
        val w = rng.nextInt(3, 8 + d)
        val h = rng.nextInt(3, 8 + d)
        return MathQuestion("Area of a ${w}×${h} rectangle?", "${w * h}", "Area = length × width.", "$w × $h = ${w * h}")
    }

    private fun perimeter(d: Int, rng: Random): MathQuestion {
        val w = rng.nextInt(3, 8 + d)
        val h = rng.nextInt(3, 8 + d)
        return MathQuestion("Perimeter of a ${w}×${h} rectangle?", "${2 * (w + h)}", "Perimeter = 2 × (L + W).", "2×($w+$h)=${2 * (w + h)}")
    }

    private fun orderOfOps(d: Int, rng: Random): MathQuestion {
        val a = rng.nextInt(2, 6 + d)
        val b = rng.nextInt(2, 5 + d)
        val c = rng.nextInt(1, 5)
        val ans = a + b * c
        return MathQuestion("$a + $b × $c = ?", "$ans", "Multiply before you add!", "$b×$c=${b * c}, then +$a = $ans")
    }

    private fun wordProblem(d: Int, rng: Random): MathQuestion {
        val packs = rng.nextInt(2, 4 + d)
        val each = rng.nextInt(3, 8 + d)
        val total = packs * each
        return MathQuestion("Maya bought $packs packs of stickers with $each in each. How many stickers?",
            "$total", "Multiply packs × stickers.", "$packs × $each = $total")
    }

    private fun trim(d: Double): String {
        return if (d == d.toLong().toDouble()) d.toLong().toString() else d.toString()
    }
}
