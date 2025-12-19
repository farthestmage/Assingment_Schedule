# Assingment_Schedule
A simple interview scheduling assingment

Assumptions taking in this 
    I only need  to create a demo function for send email, send whatsapp ,send sms, send call figuratively by a demo function

My basic thinking in this question was to refactor write code in a clean manner
I create two csv files as output ramTodo.csv , shyamTodo.csv  and sorted the data from calendy api 
adding to it I created check_status to check if the user has scheduled the meeting or not to not waste time.
``` bash
I follow three cycles
    T0 + 2 (send email) 
    T' + 3 (send email + whatsapp)
    T' + 2 (send email + whatsapp + sms )
    If Round = = 3 
            Call also
```
I parased all elements to be data ready and sorted the data by date 
