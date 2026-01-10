"""     Albion Online API Project
        API DOCUMENTATION
    >>> https://old.west.albion-online-data.com/api/swagger/index.html

        AO ITEMS FORMATTED TEXT
    >>> https://github.com/broderickhyman/ao-bin-dumps/blob/master/formatted/items.txt
⠀⠀⠀⠀⠀⠀⣀⣤⡤
⠀⠀⠀⠀⢀⣾⣿⠋
⠀⠀⠀⣠⣾⣿⡟
⠀⠀⢸⠛⠉⢹⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡠⠄⠠⣀
⠀⠀⡘⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠖⠉⠀⠀⠀⣾⣿⣦⡀
⠀⠀⡇⠀⠀⠀⢡⠄⠀⠀⣀⣀⣀⣠⠊⠀⠀⠀⠀⡠⠞⠛⠛⠛⠛⡀
⠀⠀⢃⠀⠀⠀⠀⠗⠚⠉⠉⠀⠈⠁⠀⠀⠀⢀⡔⠁⠀
⠀⠀⠸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣶⣄⠲⡎
⠀⠀⠀⠃⠀⠀⢠⣤⡀⠀⠀⠀⠀⣿⣿⣿⠀⠘⡄
⠀⠀⠀⡆⠀⠀⣿⣿⡇⠀⠀⠀⠀⠈⠛⠉⣴⣆⢹⡄
⠀⠀⠀⣇⢰⡧⣉⡉⠀⠀⢀⡀⠀⣀⣀⣠⣿⡷⢠⡇
⠀⠀⠀⢻⠘⠃⠈⠻⢦⠞⠋⠙⠺⠋⠉⠉⠉⢡⠟
⠀⠀⠀⠀⠳⢄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠋⠀⠀
[]=========================[]

"""

from gathering_funs import *

API_HOST= "https://west.albion-online-data.com"
API_URL= "https://west.albion-online-data.com/api/v2/stats/prices/"
                                                                        
items_of_interest= ["T7_MAIN_FROSTSTAFF_KEEPER", "T7_MAIN_FROSTSTAFF_KEEPER@1", 
                    "T7_MAIN_FROSTSTAFF_KEEPER@2", "T7_MAIN_FROSTSTAFF_KEEPER@3", 
                    "T7_MAIN_FROSTSTAFF_KEEPER@4"]
cities=            ["Thetford", "Martlock", "Lymhurst", "Bridgewatch", "Fort Sterling", "Caerleon", "Black Market"]
qualities=         [2, 3, 4]

# >>> FETCH DATA
market_data= fetch_market_data(API_URL, items_of_interest, cities, qualities)

# >>> SAVE TO CSV
to_csv= save_market_data(market_data, "cursed_staff")