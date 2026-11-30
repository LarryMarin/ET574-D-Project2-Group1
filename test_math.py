#Larry Marin SID: 23656183

import unittest
from my_math import fibonacci, mean, pow, area_of_circle, factorial, is_prime, divisors, sqrt

class TestMyMath(unittest.TestCase):
    # ----- fibonacci-----
    # test if the fabonacci() returns expected values
    # i.e. fibonacci(0) = 0, fibonacci(1)= 1, ..., fibonacci(6)= 8
    def test_fibonacci_basic(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(2), 1)
        self.assertEqual(fibonacci(3), 2)
        self.assertEqual(fibonacci(6), 8)

    # test if an invalid value passed in will raise either an error  
    def test_fibonacci_bad_inputs(self):
        #test if error will raise when a negative number (-1) is passed in
        with self.assertRaises((TypeError, ValueError)):
            fibonacci(-1)

     	#test if error will raise when a float number (3.5) is passed in
        with self.assertRaises((TypeError, ValueError)):
            fibonacci(3.5)        

        #test if error will raise when an invalid type (string "7") is passed in
        with self.assertRaises((TypeError, ValueError)):
            fibonacci("7") 

    # test if the Fibonacci rule is implemented correctly: F(n) = F(n-1) + F(n-2), for n >= 2
    def test_fibonacci_relation(self):
        self.assertEqual(fibonacci(7), fibonacci(6) + fibonacci(5))
        self.assertEqual(fibonacci(10), fibonacci(9) + fibonacci(8))       

    # ----- mean -----
    # test if the mean of a group of numbers passed in will return an expected result
    # use assertAlmostEqual() when comparing float numbers.
    def test_mean_basic(self):
        #the mean of numbers 1,2,3 is 2.0
        self.assertAlmostEqual(mean([1, 2, 3]), 2.0)

	#the mean of two numbers 1.5 and 2.5 is 2.0
        self.assertAlmostEqual(mean([1.5, 2.5]), 2.0)

        #the mean of four 0's is 0
        self.assertAlmostEqual(mean([0, 0, 0, 0]), 0.0)

    #test special cases
    def test_mean_singleton_and_mixed(self):
        #the mean of one number passed should be itself
        self.assertAlmostEqual(mean([42]), 42.0)
        #the mean of integer and float numbers mixed, i.e. 1, 2.0 and 3, should be 2.0.
        self.assertAlmostEqual(mean([1, 2.0, 3]), 2.0)

    #test error handles
    def test_mean_errors(self):
        #test if error will raise if no number is passed in.
        with self.assertRaises((ValueError, ZeroDivisionError)):
            mean([])
        #test if error will raise if an invalid data type (string "two") is passed in.
        with self.assertRaises((TypeError, ValueError)):
            mean([1, "two", 3])  

    
     # ----- pow -----
    # test basic power calculations
    def test_pow_basic(self):
        self.assertEqual(pow(2, 3), 8)
        self.assertEqual(pow(5, 2), 25)
        self.assertEqual(pow(10, 0), 1)
        self.assertEqual(pow(7, 1), 7)

    # test negative exponents
    def test_pow_negative_exponents(self):
        self.assertAlmostEqual(pow(2, -2), 0.25)
        self.assertAlmostEqual(pow(4, -1), 0.25)

    # test special cases
    def test_pow_special_cases(self):
        self.assertEqual(pow(0, 5), 0)
        self.assertEqual(pow(1, 100), 1)
    # ----- area_of_circle -----
    # test basic circle area calculations
    def test_area_of_circle_basic(self):
        self.assertAlmostEqual(area_of_circle(1), 3.141592653589793)
        self.assertAlmostEqual(area_of_circle(2), 12.566370614359172)
        self.assertAlmostEqual(area_of_circle(5), 78.53981633974483)

    # test zero radius
    def test_area_of_circle_zero(self):
        self.assertEqual(area_of_circle(0), 0)

    # test invalid radius
    def test_area_of_circle_bad_inputs(self):
        with self.assertRaises((TypeError, ValueError)):
            area_of_circle(-1)

        with self.assertRaises((TypeError, ValueError)):
            area_of_circle("5")   

        # ----- factorial -----
    # test typical values: 5! = 120 and 3! = 6
    def test_factorial_basic(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(3), 6)

    # test edge cases: 0! and 1! are both 1
    def test_factorial_zero_and_one(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)

    # test if an error is raised for a negative number, a decimal, and a string
    def test_factorial_bad_inputs(self):
        with self.assertRaises(ValueError):
            factorial(-1)

        with self.assertRaises(TypeError):
            factorial(3.5)

        with self.assertRaises(TypeError):
            factorial("5")

    # ----- is_prime -----
    # test typical values: 7 is prime, 10 is not
    def test_is_prime_basic(self):
        self.assertTrue(is_prime(7))
        self.assertFalse(is_prime(10))

    # test edge cases: 2 is the smallest prime, 0 and 1 are not prime
    def test_is_prime_edge_cases(self):
        self.assertTrue(is_prime(2))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(0))

    # test if an error is raised for a decimal and a string
    def test_is_prime_bad_inputs(self):
        with self.assertRaises(TypeError):
            is_prime(7.5)

        with self.assertRaises(TypeError):
            is_prime("7")
if __name__ == "__main__":
    unittest.main(verbosity=2)

       # -------- divisors --------
    # Test typical values: 1 has only one divisor,
    # # 6 has four divisors, 12 has six divisors,
    # # and 7 has two divisors.

    def test_divisors_basic(self):
        self.assertEqual(divisors(1), [1])
        self.assertEqual(divisors(6), [1, 2, 3, 6])
        self.assertEqual(divisors(12), [1, 2, 3, 4, 6, 12])
        self.assertEqual(divisors(7), [1, 7])
        # Test invalid inputs: zero and negative numbers
        # raise a ValueError because n must be positive.
        # Decimal numbers, strings, and booleans raise a
       # TypeError because n must be an integer.

    def test_divisors_bad_inputs(self):
        with self.assertRaises(ValueError):
            divisors(0)

        with self.assertRaises(ValueError):
            divisors(-5)

        with self.assertRaises(TypeError):
            divisors(2.5)

        with self.assertRaises(TypeError):
            divisors("10")

        with self.assertRaises(TypeError):
            divisors(True)
if __name__ == "__main__":
    unittest.main(verbosity=2)
        
        # -------- sqrt --------
    # Test typical values: the square root of 0, 1, 4, 9,
    # and 25 should return 0, 1, 2, 3, and 5.
    # Also test the square root of 2 to check that the
    # function handles decimal results accurately.

    def test_sqrt_basic(self):
        self.assertAlmostEqual(sqrt(0), 0)
        self.assertAlmostEqual(sqrt(1), 1)
        self.assertAlmostEqual(sqrt(4), 2)
        self.assertAlmostEqual(sqrt(9), 3)
        self.assertAlmostEqual(sqrt(25), 5)
        self.assertAlmostEqual(sqrt(2), 1.41421356, places=5)
        
    # Test invalid inputs: strings and booleans raise a
    # TypeError because the input must be a number.
    # Negative numbers raise a ValueError because the
    # square root of a negative number is not supported.

    def test_sqrt_bad_inputs(self):
        with self.assertRaises(TypeError):
            sqrt("4")

        with self.assertRaises(TypeError):
            sqrt(True)

        with self.assertRaises(ValueError):
            sqrt(-1)
