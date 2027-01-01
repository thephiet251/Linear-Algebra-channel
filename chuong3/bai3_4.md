# Lesson 3.4: YouTube text

## Title

Change of basis matrix without the confusion | Linear Algebra 3.4

## Description

Start from the standard basis, where coordinates are just read. Call it I. The matrix P(E→I) has the basis vectors as columns. From there, build P(F→E) step by step: a combination of columns is a matrix times coordinates, then transition times transition times coordinates. Compute it with an inverse, or with one row reduction, and always know its direction. Then chain three bases, and recover an unknown basis.

0:00 The problem
0:10 The standard basis
0:34 Just read the coordinates
0:55 From E to the standard basis I
1:45 The same for polynomials
2:05 From F to E
2:31 Build it step by step
3:02 Way 1: inverse, then multiply
3:25 Way 1: one column at a time
3:48 Way 2: row reduction
4:37 Go backwards: the inverse
4:59 Three bases
5:19 Find the basis E
5:44 Remember
6:07 Your turn

Practice: P(F→E) = [1 1 0; 0 1 1; 0 0 1] and P(F→G) = [1 0 0; 1 1 0; 0 0 1]. Find P(G→E). Leave your answer in the comments!

Source code: https://github.com/thephiet251/Linear-Algebra-channel

#linearalgebra #math

## Tags

linear algebra, change of basis, transition matrix, coordinates, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: P(G→F) is the inverse of P(F→G): [1 0 0; −1 1 0; 0 0 1]. So P(G→E) = P(F→E) P(G→F) = [0 1 0; −1 1 1; 0 0 1].
