<a name="readme-top"></a>

# Program - Sequences and Summations: Find a specific Fibonacci number and verify a summation formula

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework10/blob/main/fibo.PNG)

Due: Tue Jun 11, 2024 11:59pmDue: Tue Jun 11, 2024 11:59pm
Ungraded, 100 Possible Points100 Points Possible
Attempt
Submitted on Jun 10, 2024 10:24amSubmitted on Jun 10, 2024 10:24am
NEXT UP: Review Feedback
Attempt 1 Score:N/A
Unlimited Attempts Allowed
Purpose: 

To investigate recurrence relationships and summations by creating a program to compute the nth Fibonaccci number and the sum of all numbers up to another given value.
Requirements: 

Create a program in Python, Java, C, or C++ 

    Read in an integer number
    Compute and display the corresponding Fibonacci number using a recursive algorithm (NOTE: display only the number, not the sequence)
    Read in a second integer
    Compute and display the summation of all the integer values (NOT Fibonacci numbers) from one to that element, comparing the result to the formula     

     
        Use a loop to find the sum of all the numbers from 1 to n, then compare it to the result of the formula above
        If they are the same say they are the same, if they are different, report that

The recursive algorithm for Fibonacci:

fibo(n)
if (n < 2)
     return n
else
   return fibo(n-1) + fibo(n-2)

Note that once n gets bigger than approximately 47, if you are using an integer function, you will begin to get invalid results. You are discouraged from using BigInteger in Java... Due to the dynamic nature of Python you will not see overflow in those programs.

Once you have written and tested your program. Turn in only the source code on Canvas.  Be  sure to properly comment your code.

 
Fibo and summation		
Fibo and summation
Criteria	Ratings	Pts
Program compiles
	
20 pts
Full Marks
18 pts
No more than 3 minor errors to fix to compile
12 pts
Major modifications needed to make program compile and function properly
0 pts
No Marks
	
/ 20 pts
Program language used appropriately
	
20 pts
Full Marks
0 pts
No Marks
	
/ 20 pts
Program commented appropriately
	
15 pts
Full Marks
12 pts
Good header comments (name, date, file name, description) but few inline comments
10 pts
Good header but no inline comments
7 pts
Very little more than programmer name and a few comments
0 pts
No Comments
	
/ 15 pts
Program design is logical
	
20 pts
Well thought out structure and organization of the code
15 pts
Poor use of language capabilities in organizing the code solution (for example, multiple independent if statements instead of if-else for mutually exclusive conditions)
0 pts
No Marks
	
/ 20 pts
Fibonacci is implemented recursively and provides the correct answer
	
10 pts
Full Marks
0 pts
No Marks
	
/ 10 pts
Output is well formated
	
5 pts
Full Marks
0 pts
No Marks
	
/ 5 pts
Summation is implemented correctly and provides the correct answer
	
10 pts
Full Marks
0 pts
No Marks
	
/ 10 pts
Total Points: 0

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
