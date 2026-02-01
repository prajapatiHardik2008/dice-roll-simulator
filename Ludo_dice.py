import random
num = random.randint(1,6)
dice = {
         1:[ "_______ ",
            "|       |" ,
            "|   .   |" ,
            "|       |" ,
            "|_______|"
            ],
            2:["_______ ",
              "| .     |" ,
              "|       |" ,
              "|     . |" ,
              "|_______|"
            ],
            3:["_______ ",
              "| .     |" ,
              "|   .   |" ,
              "|     . |" ,
              "|_______|"
            ],
            4:["_______ ",
              "| .   . |" ,
              "|       |" ,
              "| .   . |" ,
              "|_______|"
            ],
            5:["_______ ",
              "| .   . |" ,
              "|   .   |" ,
              "| .   . |" ,
              "|_______|"
            ],
            6:["_______ ",
              "| .   . |" ,
              "| .   . |" ,
              "| .   . |" ,
              "|_______|"
            ]
         }
for line in dice[num]:
            print(line)
       
# if(num == 1):
#      for line in dice[1]:
#             print(line)
            
# elif(num == 2):
#      for line in dice[2]:
#             print(line)
            
# elif(num == 3):
#      for line in dice[3]:
#             print(line)
            
# elif(num == 4):
#      for line in dice[4]:
#             print(line)
            
# elif(num == 5):
#      for line in dice[5]:
#             print(line)
# else:
#       for line in dice[6]:
#             print(line)