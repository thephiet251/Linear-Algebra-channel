# Lesson 4.3: YouTube text

## Title

Project a vector onto a plane | Linear Algebra 4.3

## Description

Find the orthogonal projection of a vector onto a subspace, and the distance to it, with a general inner product (x, y) = xᵀGy. One matrix product, rows times G times columns, gives the whole system in any dimension. If there is only one normal direction, remove the normal part instead.

0:00 The problem
0:10 The picture
0:36 Way 1: find a and b
0:58 Rows × G × columns gives the system
1:27 Solve, then build p
1:43 The distance uses G too
2:05 Way 2: find the normal n
2:32 Way 2: remove the normal part
2:58 F is given by an equation
3:28 Put x into the equation
3:57 Remember
4:20 Your turn

Practice: With (x, y) = x₁y₁ + x₁y₂ + x₂y₁ + 3x₂y₂ + x₃y₃ + 2x₄y₄ in R⁴, project x = (0, 4, 0, 1) onto F = span{(1, 1, 0, 0), (0, 1, 1, 1)}, and find the distance from x to F. Leave your answer in the comments!

Source code: https://github.com/thephiet251/Linear-Algebra-channel

#linearalgebra #math

## Tags

linear algebra, orthogonal projection, distance to a plane, normal vector, euclidean space, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: Rows times G is [2 4 0 0; 1 3 1 2]. Times the columns [f₁ f₂ | x] gives [6 4 | 16; 4 6 | 14], so a = 2 and b = 1. The projection is p = (2, 3, 1, 1). Then x − p = (−2, 1, −1, 0), (x − p, x − p) = 4, and the distance is 2.
