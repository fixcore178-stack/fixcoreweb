// Enquiry suggestions only. Never infer price, parts availability or service eligibility.
const series = (prefix:string, models:string) => models.split('|').map(m=>prefix+' '+m);
export const phones: Record<string,string[]> = {
 Apple: series('iPhone','17 Pro Max|17 Pro|17|Air|16 Pro Max|16 Pro|16 Plus|16|16e|15 Pro Max|15 Pro|15 Plus|15|14 Pro Max|14 Pro|14 Plus|14|13 Pro Max|13 Pro|13|13 mini|12 Pro Max|12 Pro|12|12 mini|11 Pro Max|11 Pro|11|XS Max|XS|XR|X|8 Plus|8|7 Plus|7|SE (2022)|SE (2020)'),
 Samsung: series('Galaxy','S26 Ultra|S26+|S26|S25 Ultra|S25+|S25|S25 FE|S24 Ultra|S24+|S24|S24 FE|S23 Ultra|S23+|S23|S23 FE|S22 Ultra|S22+|S22|S21 Ultra|S21+|S21 FE|S21|S20 FE|S20+|S20|Note20 Ultra|Note20|Note10+|A56|A55|A54|A53|A52|A51|A36|A35|A34|A33|A32|A26|A25|A24|A23|A22|A21s|A17|A16|A15|A14 5G|A14|A13|A12|A11|A10|A07|A06|A05s|A05|A04s|A04|A03 Core|A03s|A03|Z Fold7|Z Fold6|Z Fold5|Z Flip7|Z Flip6|Z Flip5'),
 Google:series('Pixel','10 Pro XL|10 Pro|10|9 Pro XL|9 Pro|9|9a|8 Pro|8|8a|7 Pro|7|7a|6 Pro|6|6a|5'),
 Motorola:series('Moto','G Power (2025)|G Power (2024)|G Stylus 5G (2024)|G Play (2024)|G 5G (2024)|G85|G84|G54|G34|G24|G14|E13').concat('Edge 50 Pro','Edge 40','Razr 50'),
 Xiaomi:series('Redmi','Note 14 Pro|Note 14|Note 13 Pro|Note 13|Note 12 Pro|Note 12|Note 11|Note 10|14C|13C|12C|10C|9A').concat('14 Ultra','13T','POCO X6 Pro','POCO X5'),
 Huawei:'P30 Pro|P30|P30 lite|P40 Pro|P40 lite|P50 Pro|Mate 20 Pro|Mate 30 Pro|nova 9|nova 11'.split('|'),
 OPPO:'A18|A38|A58|A78|A96|Reno10|Reno11|Reno12|Find X5 Pro'.split('|'),
 realme:'C35|C53|C55|C67|C75|11 Pro|12 Pro|13 Pro|GT 6'.split('|'),
 Infinix:'HOT 50|HOT 40|HOT 40i|HOT 30|SMART 9|SMART 8|SMART 7|NOTE 40|NOTE 30|ZERO 30'.split('|'),
 TECNO:'SPARK 30|SPARK 20 Pro|SPARK 20|SPARK 10|CAMON 30|CAMON 20|POP 8|POP 7|POVA 6'.split('|'),
 OnePlus:'13|13R|12|12R|11|10 Pro|9 Pro|Nord 4|Nord N30 5G'.split('|'),
 HONOR:'X9b|X8b|X7a|90|200|Magic6 Pro'.split('|'),
 Nokia:'G42 5G|G22|G21|G20|C32|C22|C21 Plus'.split('|'),
 LG:'Stylo 6|Stylo 5|K51|K40|Velvet|V60 ThinQ'.split('|'),
 TCL:'40 SE|30 SE|30 XE 5G|20 SE|10L'.split('|')
};
