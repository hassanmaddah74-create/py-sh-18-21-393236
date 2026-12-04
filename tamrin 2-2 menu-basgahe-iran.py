







import os

from math import ceil

while True:

 print(" be bashgah badansazi iran khosh amadid:")

 menu_Tamrin_barname_bashgahiran=input("1.tamrin egkhtesasi     2.tamrin gorohi         3.tamrin yooga         4.exit:")
 while True:
     match menu_Tamrin_barname_bashgahiran:
        case"1":
            menu_Tamrin_egkhtesasi_basgahiran=input("1.tamrin ba morabi  150000   2. tamrin ba emkhnat   200000   3.exit:")
            match menu_Tamrin_egkhtesasi_basgahiran:
             case"1":
                  tedad_tamrinbamorabi=int(input("tedad tamrin ba morabi:"))
                  mablaghe_tamrinbamorabi=150*tedad_tamrinbamorabi*1.1
                  print(ceil(mablaghe_tamrinbamorabi))
                  continue
             case"2":
                  tedad_tamrinbaemkhnat=int(input("tedad_tamrinbaemkhnat:"))
                  mablaghe_tamrinbaemkhnat=200*tedad_tamrinbaemkhnat*1.1
                  print(ceil(mablaghe_tamrinbaemkhnat))
                  continue
             case"3":
                  break
        case "2":
            menu_Tamrin_gorohi_basgahiran=input("1.tamrinbatredmil   210000   2.tamrinbadocharche   180000    3.exit:")
            match menu_Tamrin_gorohi_basgahiran:    
             case"1":
                   tedad_tamrinbatredmil=int(input("tedad tamrinbatredmil:"))
                   mablaghe_tamrinbatredmil=210*tedad_tamrinbatredmil*1.1
                   print(ceil(mablaghe_tamrinbatredmil))
                   continue
             case"2":
                  teded_tamrinbadocharche=int(input("teded tamrinbadocharche:"))
                  mablaghe_tamrinbadocharche=180*teded_tamrinbadocharche*1.1
                  print(ceil(mablaghe_tamrinbadocharche))
                  continue
             case"3":
              break
        case"3":
            menu_tamrin_yooga_bashgahiran=input("1.tamrin hata  250    2.tamrin yeen  280    3.tamrin power   300  4.exit:")
            match menu_tamrin_yooga_bashgahiran:  
             case"1":
                  tedad_tamrinhata=int(input("tedad tamrinhata:"))
                  mablaghe_tamrinhata=250*tedad_tamrinhata*1.1
                  print(ceil(mablaghe_tamrinhata))
                  continue
             case"2":
                  tedad_tamrinyeen=int(input("tedad tamrinyeen:"))
                  mablaghe_tamrinyeen=280*tedad_tamrinyeen*1.1
                  print(ceil(mablaghe_tamrinyeen))
                  continue
             case"3":
                  tedad_tamrinpower=int(input("teded tamrinpower:"))
                  mablaghe_tamrinpower=300*tedad_tamrinpower*1.1
                  print(ceil(mablaghe_tamrinpower))
             case"4":
              break
        case"4":
            print("be omid didar mojadad .")
            break
     break        


  




      
      

     

