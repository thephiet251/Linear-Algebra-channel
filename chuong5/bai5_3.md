# Lesson 5.3: YouTube text

## Title

Kernel and image of a linear map | Linear Algebra 5.3

## Description

What a linear map is, how to write its matrix, and what the kernel and the image mean. Test a vector in the kernel with one product. Test a vector in the image with one row reduction, and read both dimensions from the same reduction.

0:00 The problem
0:28 The matrix of f
0:52 See the kernel and the image
1:21 Test the kernel: A × column = 0
1:44 Test the image: reduce [A | y]
2:12 Both dimensions from the rank
2:44 Rank = number of rows
3:09 Remember
3:27 Your turn

Practice: f(x) = (x₁ + 2x₂ + x₄, 2x₁ + 4x₂ + x₃ + x₄, 3x₁ + 6x₂ + x₃ + 2x₄). Find the dimensions of the kernel and the image, k so that (k, 1, 2, 2) is in the kernel, and m so that (1, 1, m) is in the image. Leave your answer in the comments!

Source code: https://github.com/thephiet251/Linear-Algebra-channel

#linearalgebra #math

## Tags

linear algebra, linear transformation, kernel, image, rank nullity theorem, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: Reduce [A | y]: the rows become (1, 2, 0, 1 | 1), (0, 0, 1, −1 | −1), (0, 0, 0, 0 | m − 2). The rank is 2, so dim im f = 2 and dim ker f = 4 − 2 = 2. The last row gives m = 2. For the kernel, k + 2 + 2 = 0 gives k = −4, and the other two entries are zero too.
