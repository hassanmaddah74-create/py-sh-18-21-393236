






 
from math import ceil



while True:

    print("welcome to cafe resturan arad" "*****"
    "Omidvaram roz khobi dashte bashi.:")

    menu_cafe_resturan_arad=input("1.cafe shpoe      2.resturan      3.exit:")
    while True:
        match menu_cafe_resturan_arad:
            case"1":
                menu_cafe_shope_arad=input("1.espersoo    200000    2.tork     350000    3.americano  250000    4.nescafe    350000   5.damnoosh   550000  6.exite:")
                match menu_cafe_shope_arad:
                    case"1":
                        tedad_espersoo=int(input("tedad espersoo:"))
                        mablaghe_espersoo=200*tedad_espersoo*1.1
                        print(ceil(mablaghe_espersoo))
                        continue  
                    case"2":
                        tedad_tork=int(input("tedad tork:"))
                        mablaghe_tork=350*tedad_tork*1.1
                        print(ceil(mablaghe_tork))
                        continue
                    case"3": 
                        tedad_americano=int(input("tedad americano:"))
                        mablaghe_americano=250*tedad_americano*1.1
                        print(ceil(mablaghe_americano))
                        continue  
                    case"4": 
                        tedad_nescafe=int(input("tedad nescafe:"))
                        mablaghe_nescafe=350*tedad_nescafe*1.1
                        print(ceil(mablaghe_nescafe))
                        continue
                    case"5":             
                        tedad_damnoosh=int(input("tedad damnoosh:"))
                        mablaghe_damnoosh=250*tedad_damnoosh*1.1
                        print(ceil(mablaghe_damnoosh))        
                        continue
                    case"6":
                        break
        match menu_cafe_resturan_arad:
            case"2":
                menu_resturan_arad=input("1.snacke    600000    2.penini     7000000    3.kerep morghe    800000    4.tako    650000   5.homoshe   550000  6.exite:")
                match menu_resturan_arad:           
                    case"1":     
                        tedad_snacke=int(input("tedad snacke:"))
                        mablaghe_snacke=600*tedad_snacke*1.1
                        print(ceil(mablaghe_snacke))
                        continue
                    case"2": 
                        tedad_penini=int(input("tedad penini:"))
                        mablaghe_penini=700*tedad_penini*1.1
                        print(ceil(mablaghe_penini))
                        continue
                    case"3":
                        tedad_kerep_morghe=int(input("tedad kerepmorghe:"))
                        mablaghe_kerep_morghe=800*tedad_kerep_morghe*1.1
                        print(ceil(mablaghe_kerep_morghe))
                        continue
                    case"4":
                        tedad_tako=int(input("tedad tako:"))
                        mablaghe_tako=800*tedad_tako*1.1
                        print(ceil(mablaghe_tako))
                        continue
                    case"5":
                        tedad_homoshe=int(input("tedad homoshe:"))      
                        mablaghe_homoshe=550*tedad_homoshe*1.1
                        print(ceil(mablaghe_homoshe))
                        continue
                    case"6":
                        break
            case"3":
                print("Sepas az hozor shoma")
                break  
        break
           
    
     
        

