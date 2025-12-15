
import time
import random 

print("--------------Welcome to  KentKart services!!!--------------")

first=input("please press:\n 1.Online Transactions\n 2.Bus information\n 3.My Account\n : ")

kentkard=[]
balance=20
credit_card=[]
if first=="1":
    print("---Recharge Your kentkart---")
    online_tran=int(input("Enter your KentKard Number please: "))
    kentkard.append(online_tran)
    payment=input("please press:\n 1.Online Charge\n 2.check Balance\n : ")
    if payment=="1":
        credits_cards=input("-> Select the method of the payment:\n 1)Pay with Masterpass\n 2)credit card\n")
        online=int(input("--> Select the amount you want to topup to your card: \n 50TL\n 100TL\n 200TL\n 300TL\n 400TL\n 500TL\n : "))
        balance+=online
        print("-----  Card Information  -----\n Enter your Card Infromation")
        card_information=input("Name Your card: ")
        card_information_1=int(input("Card number: "))
        card_information_2=int(input("Month:Year:CVV:")) 
        credit_card.append(card_information)
        credit_card.append(card_information_1)
        credit_card.append(card_information_2)
    
        print("Please enter your security 6 digit code: ")
        for i in range(10,0,-1):
            second=i%60
            print(second)
            time.sleep(1)
        digit_4=int(input("------: "))
        print("Payment has been successfully recived ✔")
    elif payment=="2":
        print(balance)
elif first=="2":

    print('''------- This information was published by Alanya municipality offical website in 2025 ------- \n 

    --> Pay attention the impormation is basied on Bus number with startting point, and last stop.
    ___________________________________________________________________________________________________________

    BUS NUMBER:    STARTING POINT-LAST POINT 
    ------------------------------------------------------------------------
    1. BUS NO 1    : Yat Limanı - Kargıcak 
    2. BUS NO 2B   : Dinek      - Mahmutlar
    3. BUS NO 3    : Dinek      - Çevreyolu - Mahmutlar
    4. BUS NO 4    : Cuma pazarı - Kale
    5. BUS NO 5    : Cuma Pazarı - Tepe 
    6. BUS NO 6    : Cuma Pazarı - Hasbahçe
    7. BUS NO 7    : Cuma pazarı - Sugözü - Kütürüp
    8. BUS NO 8    : Cuma pazarı - Bektaş
    9. BUS NO 9    : Cuma pazarı - Hacımehmetli
    10. BUS NO 10  : Cuma pazarı - Dim çayı
    11. BUS NO 12  : Cuma pazarı - Değirmendere
    12. BUS NO 13  : Cuma pazarı - Bucakoluk 
    13. BUS NO 15  : Cuma Pazarı - Taşkonak
    14. BUS NO 17  : Köy Durağı  - Oba Merkiz
    15. BUS NO 18  : Köy Durağı  - Çıplakı Merkiz
    16. BUS NO 19  : Köy Durağı  - Orman Deposu 
    17. BUS NO 20  : Cuma pazarı - Karıcak 
    17. BUS NO 22  : Cuma pazarı - Mahmutlar Barbaros Cd  
    18. BUS NO 40  : Cuma Pazarı - Kestel Merkiz - Mahmutlar Atatürk Cd  
    19. BUS NO 50  : Cuma Pazarı - Konaklı - Payallar
    20. BUS NO 101 : Elikeskik   - Alantur/Üniversite
    21. BUS NO 202 : Dinek       - Üniversite
    22. BUS NO 202A: Dinek       - Akropol - Üniversite 
    23. BUS NO 202B: Dinek       - Konya Çimento - Üniversite - Yaylalı 
    24. BUS NO 303 : Dinek       - Çevreyolu - Üniversite
    25. BUS NO 305 : Üniversite  - Mahmutlar
    -----------------------------------------------------------------------
    ''')
elif first=="3":
    print('''--------------- MY ACCOUNT -------------


          1.MY Personal Infromation 
          -------------------------
          Name/Surname: Asadullah Likwal
          Studetn NO  : 240250321
          Occpuation  : student 
          College     : Alanya Alaaddin Keykubat Universtiy 
          phone NO    : 05057575355
          Email adress: asadullahlikwal5355@gmail.com

          
    
    
     ''')

else:
    print("Something went wrong please try agin later.")

print("Thank you for using Kentkart")


print("-----------------------------")

print(f'''-------- Histroy------- 
Dear User, you have succufully topup you kentkart with the number {kentkard} your current balance is {balance} 
''')

