
#function:It is a block of code it is exicuted when it is called .In python to create functions "def" key word is used.
#syntax to create fuction:'''def function:
#'''def functionname():
          #statements/function body
    # function calling()'''

#example1:
def kusuma():
    print("good morning")
kusuma() 
#note:the value that was passed into function definition is called parameters.the value that was  passed into function calling is called arguments.

# passing parameters and arguments to a function:-
def function(a):#function definition(here a is a parameter)
    print("this is value", a)
function(100)#function calling(here 100 is a argument)

#single parmeter function:-passing a single parameter to a function is called single parameter function
def function2(c):
    print(c)
function2(100)
#multiple parameter function:-passing a multiple value to a function is called as multiple parameter function.
def function3(a,b):
    print("the result:",a+b)
function3(4,5)    

#perform a floor division operation using function name is floor devision for multiple parameters
# write a program to wish a person using python function
# give short note on function calling and function definition
    
def floordivision(a,b):
     print("the result:",a//b) #Q1
floordivision(5,6)  

def alekhya():
    print("wish you many more happy returns of the day roopa") #Q2
alekhya()    

def alekhya(a):
    print("wishes:",a)
alekhya("happy birthday" )  

#arbitary argument():-arbitary is an argument which is denoted by (*)which takes multiple arguments for a single parameters and returns the result in the form of tuple.
def function(*a):
    print(a)
function(10,20,30) 

#key orgs argument():key word argument is a function which takes single parameter for multiple argument in the form of key value pairs so that the output is in dictionary formate. 
def function(**name):
    print("hi", name)
function(name="kusuma", place="rjy")

#nested functions:a function within a function is called a nested functions
def outerfunction():
   print("outer function statements")
   def innerfunction():
     print("inner function statement")
   innerfunction()    
outerfunction()
        