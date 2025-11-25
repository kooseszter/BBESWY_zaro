# Virtuális Cicapanzió – Koós Eszter BBESWY

## Hallgató
**Név:** Koós Eszter
**Neptun-kód:** BBESWY
**Tantárgy:** Szkript nyelvek  
**Téma:** Virtuális Cicapanzió  projektfeladat 
**Tagozat:** Nappali  
**Csoportazonosító:** L01  

## Feladat leírása
A program egy  grafikus felületű (tkinter) Virtuális Cicapanzió, ahol a felhasználó:
- új cicákat adhat hozzá (név, kor, fajta, nem hozzá adásával),
- megtekintheti a bent lakó cicákat listázva,
- eltávolíthat cicákat a panzióból,
- kiléphet a programból.  

A program a cicák adatait **JSON fájlban** tárolja, így az adatok a bezárás után is megmaradnak.  
A felületen egy **sétáló cica GIF** jelenik meg, amikor legalább egy cica van a panzióban.

## Függvények és modulok

### main.py
**Feladata:**  
A program indítása, fő ablak létrehozása.  

**Függvények:**
- main() – elindítja a grafikus alkalmazást.

### cat_utils.py
**Feladata:**  
Az adatok kezelése, fájlba mentése és betöltése.  

**Függvények:**
- load_cats() – betölti a cicákat a JSON fájlból  
- save_cats(cats)– elmenti a cicákat fájlba  
- add_cat(cats, name, age, breed, gender) – új cica hozzáadása minden adatával
- remove_cat(cats, name) – cica eltávolítása név alapján  

- display_KE.py *(Saját modul)*  
**Feladata:**  
A  grafikus felület és az eseménykezelés megvalósítása.  

**Osztály:**
- CatAppKE– saját osztály, a teljes GUI és logika kezelője  

**Függvények az osztályban:**
- create_widgets_KE() – grafikus elemek létrehozása  
- add_cat_KE() – új cica felvétele  
- remove_cat_KE() – cica eltávolítása  
- show_cats_KE()– lista frissítése  
- clear_fields_KE() – mezők törlése  
- check_cat_animation_KE()– animáció hívása/elrejtése  
- animate_cat_KE()– animáció futtatása  

## Grafikai modul
A program **tkinter** modult használja grafikus megjelenítésre.
Az eseménykezelés gombnyomásokhoz, listaválasztásokhoz és a legördülő menühöz kapcsolódik. 

## Animáció
A cicák mellé egy **sétáló cica animáció (cat_anim.gif)** tartozik.  
A GIF csak akkor jelenik meg, ha van legalább egy cica a listában.  
A képkockákat a program automatikusan méretezi, hogy elférjen az ablakban.

## Fájlkezelés
A cicák adatai a **`cats.json`** fájlban tárolódnak, amely automatikusan létrejön a program első futtatásakor.  
Tartalmazza: név, kor, fajta, nem.

## Osztályok
- **`CatAppKE`** – a fő alkalmazás, amely kezeli az összes grafikus és logikai eseményt.

##  Indítás
A program futtatása:
```bash
python main.py
