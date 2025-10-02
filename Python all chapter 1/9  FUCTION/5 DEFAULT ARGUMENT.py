def goodday (name, greet="thank you\n"):
# here thank you is default  argument
 print(" Good Morning "+ name + greet )
# function call with name and greet   
goodday("Ram ")
# if greet is not mention then it 
# uses default argument "thank you"
goodday("Ganesh"," thank you very much\n")
# we can give spcific greet also
goodday("Raj ")