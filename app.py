def div(num1, num2):
    try:

       answer = num1/num2
       return answer

    except Exception as e:
      return f"Error: {str(e)}"

    finally : 
       print("Thank You")   

result = div(4, 0)
print(result)

# output is :

# Thank You
# Error: division by zero

#error handling mainly  use krnne external resource ekka vada krddi 
#database connection ekak hari c;oud ekak ekka hdn connection ekk hari meva programm eken ain veddi close krnn one.error ekak avath natath
#e vage avastha valadhi me finaly block eka pavicchi krl :
       #       ex :
       #           fil ekak open karala thiynvnm eka close krnn / Databse ekath ekka connect vela thiynvnm e connection eken ain venna
# me vage devl finally block eken krnn plvn