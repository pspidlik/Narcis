# Barber by Kate

Vizuální identita Kateřiny Šťastné, barberky, která stříhá ve vlastním křesle ve Vlassalonu v Prostějově. Tenhle dokument je jediný zdroj pravdy: když se dělá nový post, ceník, karta nebo cedule, vychází se odsud.

Identita stojí na jedné myšlence: **poctivý barber střih za férovou cenu, od holky, která si tě pamatuje.** Teplý karamel jako podklad, černá jako řemeslo, červená jako podpis.

## Základní fakta

Tyhle údaje se opisují doslova. Když se něco změní, opraví se nejdřív tady.

| | |
|---|---|
| Jméno | Kateřina Šťastná (v textu klidně „Káťa“) |
| Značka | barber by kate |
| Instagram | @barber.by.kate |
| Telefon | +420 777 787 147 |
| Kde | Vlassalon, Fanderlíkova 4600/7, Prostějov, 3 min od zámku |
| Otevírá | 12. 12. 2026 (objednávky už od 7. 12. 2026) |
| Objednávky | telefonem, přes Instagram (DM) nebo osobně |
| Pánský střih (jakýkoliv, vč. stylingu) | 179 Kč |
| Úprava vousů strojkem (tvar, kontury) | 100 Kč |
| Mytí vlasů ke střihu | 50 Kč |
| Poznámka pod ceníkem | „Cena se může lišit podle časové náročnosti střihu. Vždy se domluvíme předem.“ |
| Věrnostní karta | každý 6. pánský střih zdarma, první razítko je dárek, platnost 12 měsíců, jen u Kateřiny |

## Osobnost značky

- **Osobní.** Jedno křeslo, jedna barberka. Píše se v první osobě („stříhám“, „otevírám“), ne „náš salon“.
- **Poctivá.** Konkrétní ceny bez „od“ a „na dotaz“. Když je střih časově náročnější, cena se řekne předem, nikdy až u placení.
- **Sebevědomá, ne laciná.** Nízká cena není sleva. Nikdy „AKCE!!!“, „levně“, výkřiky a blikající štítky.

Pro koho: kluci a chlapi zhruba 15–40 z Prostějova, kteří chtějí dobře vypadat a nechtějí platit za drink a masáž.

## Hlas a tón

Tykáme. Krátké věty. Čísla místo přídavných jmen.

| Ano | Ne |
|---|---|
| Od 12. prosince stříhám chlapy ve Vlassalonu. Objednat se můžeš už teď. | Vážení zákazníci, s radostí oznamujeme otevření… |
| Pánský střih 179 Kč. | Ceny již od neuvěřitelných 179 Kč!!! |
| Napiš mi do DM. | Neváhejte nás kontaktovat. |
| Každý 6. střih zdarma. | Super věrnostní program plný výhod 🔥🔥🔥 |

Emoji nejvýš jedno na příspěvek, v popisku, nikdy v grafice. Slova „barber“ a „fade“ jsou v pořádku, jiné anglicismy ne.

## Logo

Logotyp **barber by kate** je vysázený písmem Fraunces. Slovo „kate“ je v kurzívě a červené a podtrhuje ho otevřená břitva ve stejné barvě: řemeslo podepisuje jméno.

Verze (soubory jsou v sekci Assets → Logo):

| Verze | Kdy |
|---|---|
| `logo.svg`: vodorovné, černá + červená | výchozí na karamelu a krémové |
| `logo-inverzni.svg`: krémová + světlá červená | na černé ploše |
| `logo-na-vysku.svg`: „barber by“ nad „kate“ | čtvercové a úzké formáty, cedulka, razítko |
| `logo-mono-cerna.svg` / `logo-mono-kremova.svg` | jednobarevný tisk, ražba, na fotce, na červené |
| `instagram/profilovka-kremova.png` | profilová fotka (používaná): logo na výšku na krémové |

Pravidla:

- **Ochranná zóna** kolem loga je výška písmene „a“ ze slova „kate“. Do ní nesmí nic zasahovat.
- **Detaily břitvy** (čep a linka ostří) jsou ve všech souborech skutečné otvory, takže prosvítá podklad. Jednobarevné verze jsou opravdu jednobarevné (razítko, ražba, řezaná fólie).
- **Minimální velikost:** vodorovné logo 140 px / 35 mm šířky, na výšku 70 px / 18 mm. Menší se detail břitvy (čep, výbrus) ztratí.
- Logo se vkládá vždy jako hotový soubor, nikdy se nepřepisuje písmem.
- **Nedělat:** měnit barvy mimo varianty, natahovat, otáčet, dávat stín nebo obrys, oddělovat břitvu od jména, dávat logo na rušnou část fotky.

## Barvy

Poměr ploch: **karamel ~60 %, černá ~25 %, krémová ~5 %, červená ~10 %.** Jiné barvy (ani zlatá) se nepoužívají.

| Token | Hex | Role |
|---|---|---|
| `karamel` | #e6d0b1 | hlavní plocha (radiálně `karamel-svetly` → `karamel-tmavy`) |
| `cerna` | #1f1c1a | text, logo, černé plochy |
| `cervena` | #a51c29 | podpis: ručně psané nadpisy, ceny, „kate“ |
| `kremova` | #f3ece2 | text na tmavé, velké slovo v pozadí |
| `hneda` | #7a5a3a | štítky, popisky (jen ≥19 px tučně) |

Kontrasty: černá na karamelu 11:1, červená na karamelu 5:1, krémová na červené 6,4:1. Červená na černé má jen 2,3:1, proto se na tmavém používá `cervena-svetla`. Na tmavý okraj přechodu (`karamel-tmavy`) se nepíše drobný hnědý text.

## Typografie

Tři písma, každé má jednu práci. Všechna jsou zdarma na Google Fonts.

1. **Mea Culpa**: ručně psané nadpisy. Vždy červeně, minimálně 120 px na plátně 1080, nejvýš 3 slova, nikdy verzálkami. Zúžit `scaleX(0.86)`.
2. **Schibsted Grotesk**: veškerý ostatní text. Black (900) pro ceny a položky, ExtraBold (800) pro štítky ve verzálkách s prostrkáním 0,16 em, SemiBold (600) pro odstavce.
3. **Fraunces**: jen logo. Nesází se jím žádný jiný text, aby logo zůstalo jedinečné.

Hierarchie na postu: jeden ručně psaný nadpis, pak jedno číslo (cena), pak štítky a kontakt. Nikdy dva ručně psané nadpisy na jednom plátně.

## Grafické prvky

- **Velké slovo v pozadí:** jedno slovo krémově za hlavním motivem, například NAKRÁTKO. Motiv ho smí překrýt. Jen jedno na post.
- **Břitva:** z loga se smí vyjmout jen celá, jako podtržení pod jménem nebo nadpisem, vodorovně a v barvě `akcent`. Nikdy jako ilustrace zbraně (otočená špičkou k obličeji, „krvavé“ efekty).
- **Linky:** 1,5 px v barvě `linka` (patička, řádky ceníku). V ceníku vede od názvu k ceně tečkovaná vodicí linka.
- **Razítka:** kruhová, vybledlá a „roztrhaná“, červená. Jen na věrnostní kartě a v jejím zobrazení.
- **Jmenovka:** KATEŘINA ŠŤASTNÁ verzálkami s krátkými linkami po stranách, nahoře uprostřed každého postu.

Nepoužívat: lepicí pásky, zrnění, šum, tečky mezi slovy („Vlassalon · Prostějov“), rámečky kolem všeho, stíny pod textem, další barvy (oranžová, modrá…), emoji v grafice.

## Fotografie

- Skutečné místo a skutečná práce: křeslo, ruce se strojkem, hotový střih z profilu a zezadu.
- Teplé světlo, které ladí s karamelem. Žádné modré zářivky, žádný blesk do obličeje.
- Výřez z fotky se klade na karamelový přechod s měkkým stínem pod sebou.
- Tvář zákazníka jen s jeho souhlasem. Kateřinu (ani její AI avatar) nezveřejňovat bez jejího souhlasu.
- Žádné fotobanky a žádné AI generované „zákazníky“ vydávané za skutečné.

## Rozvržení postu 1080 × 1350

- Okraj 72 px ze všech stran.
- Nahoře jmenovka, pod ní ručně psaný nadpis, uprostřed motiv (křeslo, fotka), dole patička se třemi sloupci: Objednávky, Instagram a Kde.
- Cena sedí vlevo v úrovni motivu, datum nebo doplňující info vpravo. Asymetrie je v pořádku, motiv zůstává na středu.
- Carousel: slide 1 = háček (nový střih, cena), slide 2 = Poznej svou barberku (až bude skutečná fotka), poslední slide = Ceník & kontakt. Slidy se nečíslují, v patičce vlevo jen „Vlassalon, Prostějov“.

## Věrnostní karta

Formát 85 × 55 mm, spadávka 3 mm, rohy zaoblené 3 mm. Nenatíraný ofsetový papír 350 g/m² bez laminace, aby razítko nerozmazalo. Tisk jen CMYK, bez zlaté fólie: přechod mezi černou a krémovou je čistý šikmý řez. Přední strana: vlevo černá s krémovou siluetou hlavy, jménem a krátkou linkou v `cervena-svetla`, vpravo krémová se 6 políčky 3 + 3, první razítko DÁREK předtištěné, šesté políčko ZDARMA. Zadní strana: vlevo krémová s pravidly a poli Jméno a Vydáno, vpravo černá s logem na výšku (inverzní) a kontaktem.

## Kde jsou zdrojové soubory

- Logo SVG a PNG: repozitář `brand/logo/`
- Hotové posty a karta k tisku: `export/carousel/`, `export/karta-tisk/`
- Logo v editovatelné podobě: Figma soubor „Barber by Kate – logo“
