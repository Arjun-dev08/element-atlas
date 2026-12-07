import streamlit as st
import pandas as pd
import re

st.set_page_config(page_title="Element Atlas | Chemistry Explorer", page_icon="⚛️", layout="wide")

RAW = [

(1,"Hydrogen","H","1.008","Non-metal",1,1),(2,"Helium","He","4.0026","Noble gas",18,1),
(3,"Lithium","Li","6.94","Alkali metal",1,2),(4,"Beryllium","Be","9.0122","Alkaline earth metal",2,2),
(5,"Boron","B","10.81","Metalloid",13,2),(6,"Carbon","C","12.011","Non-metal",14,2),
(7,"Nitrogen","N","14.007","Non-metal",15,2),(8,"Oxygen","O","15.999","Non-metal",16,2),
(9,"Fluorine","F","18.998","Halogen",17,2),(10,"Neon","Ne","20.180","Noble gas",18,2),
(11,"Sodium","Na","22.990","Alkali metal",1,3),(12,"Magnesium","Mg","24.305","Alkaline earth metal",2,3),
(13,"Aluminium","Al","26.982","Post-transition metal",13,3),(14,"Silicon","Si","28.085","Metalloid",14,3),
(15,"Phosphorus","P","30.974","Non-metal",15,3),(16,"Sulfur","S","32.06","Non-metal",16,3),
(17,"Chlorine","Cl","35.45","Halogen",17,3),(18,"Argon","Ar","39.948","Noble gas",18,3),
(19,"Potassium","K","39.098","Alkali metal",1,4),(20,"Calcium","Ca","40.078","Alkaline earth metal",2,4),
(21,"Scandium","Sc","44.956","Transition metal",3,4),(22,"Titanium","Ti","47.867","Transition metal",4,4),
(23,"Vanadium","V","50.942","Transition metal",5,4),(24,"Chromium","Cr","51.996","Transition metal",6,4),
(25,"Manganese","Mn","54.938","Transition metal",7,4),(26,"Iron","Fe","55.845","Transition metal",8,4),
(27,"Cobalt","Co","58.933","Transition metal",9,4),(28,"Nickel","Ni","58.693","Transition metal",10,4),
(29,"Copper","Cu","63.546","Transition metal",11,4),(30,"Zinc","Zn","65.38","Transition metal",12,4),
(31,"Gallium","Ga","69.723","Post-transition metal",13,4),(32,"Germanium","Ge","72.630","Metalloid",14,4),
(33,"Arsenic","As","74.922","Metalloid",15,4),(34,"Selenium","Se","78.971","Non-metal",16,4),
(35,"Bromine","Br","79.904","Halogen",17,4),(36,"Krypton","Kr","83.798","Noble gas",18,4),
(37,"Rubidium","Rb","85.468","Alkali metal",1,5),(38,"Strontium","Sr","87.62","Alkaline earth metal",2,5),
(39,"Yttrium","Y","88.906","Transition metal",3,5),(40,"Zirconium","Zr","91.224","Transition metal",4,5),
(41,"Niobium","Nb","92.906","Transition metal",5,5),(42,"Molybdenum","Mo","95.95","Transition metal",6,5),
(43,"Technetium","Tc","[98]","Transition metal",7,5),(44,"Ruthenium","Ru","101.07","Transition metal",8,5),
(45,"Rhodium","Rh","102.906","Transition metal",9,5),(46,"Palladium","Pd","106.42","Transition metal",10,5),
(47,"Silver","Ag","107.868","Transition metal",11,5),(48,"Cadmium","Cd","112.414","Transition metal",12,5),
(49,"Indium","In","114.818","Post-transition metal",13,5),(50,"Tin","Sn","118.710","Post-transition metal",14,5),
(51,"Antimony","Sb","121.760","Metalloid",15,5),(52,"Tellurium","Te","127.60","Metalloid",16,5),
(53,"Iodine","I","126.904","Halogen",17,5),(54,"Xenon","Xe","131.293","Noble gas",18,5),
(55,"Caesium","Cs","132.905","Alkali metal",1,6),(56,"Barium","Ba","137.327","Alkaline earth metal",2,6),
(57,"Lanthanum","La","138.905","Lanthanide",3,6),(58,"Cerium","Ce","140.116","Lanthanide",None,6),
(59,"Praseodymium","Pr","140.908","Lanthanide",None,6),(60,"Neodymium","Nd","144.242","Lanthanide",None,6),
(61,"Promethium","Pm","[145]","Lanthanide",None,6),(62,"Samarium","Sm","150.36","Lanthanide",None,6),
(63,"Europium","Eu","151.964","Lanthanide",None,6),(64,"Gadolinium","Gd","157.25","Lanthanide",None,6),
(65,"Terbium","Tb","158.925","Lanthanide",None,6),(66,"Dysprosium","Dy","162.500","Lanthanide",None,6),
(67,"Holmium","Ho","164.930","Lanthanide",None,6),(68,"Erbium","Er","167.259","Lanthanide",None,6),
(69,"Thulium","Tm","168.934","Lanthanide",None,6),(70,"Ytterbium","Yb","173.045","Lanthanide",None,6),
(71,"Lutetium","Lu","174.967","Lanthanide",3,6),(72,"Hafnium","Hf","178.49","Transition metal",4,6),
(73,"Tantalum","Ta","180.948","Transition metal",5,6),(74,"Tungsten","W","183.84","Transition metal",6,6),
(75,"Rhenium","Re","186.207","Transition metal",7,6),(76,"Osmium","Os","190.23","Transition metal",8,6),
(77,"Iridium","Ir","192.217","Transition metal",9,6),(78,"Platinum","Pt","195.084","Transition metal",10,6),
(79,"Gold","Au","196.967","Transition metal",11,6),(80,"Mercury","Hg","200.592","Transition metal",12,6),
(81,"Thallium","Tl","204.38","Post-transition metal",13,6),(82,"Lead","Pb","207.2","Post-transition metal",14,6),
(83,"Bismuth","Bi","208.980","Post-transition metal",15,6),(84,"Polonium","Po","[209]","Post-transition metal",16,6),
(85,"Astatine","At","[210]","Halogen",17,6),(86,"Radon","Rn","[222]","Noble gas",18,6),
(87,"Francium","Fr","[223]","Alkali metal",1,7),(88,"Radium","Ra","[226]","Alkaline earth metal",2,7),
(89,"Actinium","Ac","[227]","Actinide",3,7),(90,"Thorium","Th","232.038","Actinide",None,7),
(91,"Protactinium","Pa","231.036","Actinide",None,7),(92,"Uranium","U","238.029","Actinide",None,7),
(93,"Neptunium","Np","[237]","Actinide",None,7),(94,"Plutonium","Pu","[244]","Actinide",None,7),
(95,"Americium","Am","[243]","Actinide",None,7),(96,"Curium","Cm","[247]","Actinide",None,7),
(97,"Berkelium","Bk","[247]","Actinide",None,7),(98,"Californium","Cf","[251]","Actinide",None,7),
(99,"Einsteinium","Es","[252]","Actinide",None,7),(100,"Fermium","Fm","[257]","Actinide",None,7),
(101,"Mendelevium","Md","[258]","Actinide",None,7),(102,"Nobelium","No","[259]","Actinide",None,7),
(103,"Lawrencium","Lr","[266]","Actinide",3,7),(104,"Rutherfordium","Rf","[267]","Transition metal",4,7),
(105,"Dubnium","Db","[268]","Transition metal",5,7),(106,"Seaborgium","Sg","[269]","Transition metal",6,7),
(107,"Bohrium","Bh","[270]","Transition metal",7,7),(108,"Hassium","Hs","[277]","Transition metal",8,7),
(109,"Meitnerium","Mt","[278]","Transition metal",9,7),(110,"Darmstadtium","Ds","[281]","Transition metal",10,7),
(111,"Roentgenium","Rg","[282]","Transition metal",11,7),(112,"Copernicium","Cn","[285]","Transition metal",12,7),
(113,"Nihonium","Nh","[286]","Post-transition metal",13,7),(114,"Flerovium","Fl","[289]","Post-transition metal",14,7),
(115,"Moscovium","Mc","[290]","Post-transition metal",15,7),(116,"Livermorium","Lv","[293]","Post-transition metal",16,7),
(117,"Tennessine","Ts","[294]","Halogen",17,7),(118,"Oganesson","Og","[294]","Noble gas",18,7)
]

VALENCY = {1: '1', 2: '0', 3: '1', 4: '2', 5: '3', 6: '2, 4', 7: '3, 5', 8: '2', 9: '1', 10: '0', 11: '1', 12: '2', 13: '3', 14: '4', 15: '3, 5', 16: '2, 4, 6', 17: '1, 3, 5, 7', 18: '0', 19: '1', 20: '2', 21: '3', 22: '2, 3, 4', 23: '2, 3, 4, 5', 24: '2, 3, 6', 25: '2, 4, 7', 26: '2, 3', 27: '2, 3', 28: '2, 3', 29: '1, 2', 30: '2', 31: '3', 32: '2, 4', 33: '3, 5', 34: '2, 4, 6', 35: '1, 3, 5, 7', 36: '0', 37: '1', 38: '2', 39: '3', 40: '4', 41: '3, 5', 42: '2, 3, 4, 5, 6', 43: '4, 7', 44: '2, 3, 4, 6, 8', 45: '1, 3', 46: '2, 4', 47: '1', 48: '2', 49: '1, 3', 50: '2, 4', 51: '3, 5', 52: '2, 4, 6', 53: '1, 3, 5, 7', 54: '0', 55: '1', 56: '2', 57: '3', 58: '3, 4', 59: '3, 4', 60: '3', 61: '3', 62: '2, 3', 63: '2, 3', 64: '3', 65: '3, 4', 66: '3', 67: '3', 68: '3', 69: '3', 70: '2, 3', 71: '3', 72: '4', 73: '5', 74: '4, 6', 75: '2, 4, 6, 7', 76: '2, 3, 4, 6, 8', 77: '3, 4', 78: '2, 4', 79: '1, 3', 80: '1, 2', 81: '1, 3', 82: '2, 4', 83: '3, 5', 84: '2, 4, 6', 85: '1, 3, 5, 7', 86: '0', 87: '1', 88: '2', 89: '3', 90: '4', 91: '4, 5', 92: '3, 4, 5, 6', 93: '3, 4, 5, 6, 7', 94: '3, 4, 5, 6', 95: '2, 3, 4, 5, 6', 96: '3', 97: '3, 4', 98: '3, 4', 99: '3', 100: '3', 101: '2, 3', 102: '2, 3', 103: '3', 104: 'Predicted / not well established', 105: 'Predicted / not well established', 106: 'Predicted / not well established', 107: 'Predicted / not well established', 108: 'Predicted / not well established', 109: 'Predicted / not well established', 110: 'Predicted / not well established', 111: 'Predicted / not well established', 112: 'Predicted / not well established', 113: 'Predicted / not well established', 114: 'Predicted / not well established', 115: 'Predicted / not well established', 116: 'Predicted / not well established', 117: 'Predicted / not well established', 118: 'Predicted / not well established'}
COVALENT_RADIUS_PM = {1: 31, 5: 84, 6: 76, 7: 71, 8: 66, 9: 57, 14: 111, 15: 107, 16: 105, 17: 102, 35: 120, 53: 139, 3: 128, 4: 96, 11: 166, 12: 141, 13: 121, 19: 203, 20: 176, 21: 170, 22: 160, 23: 153, 24: 139, 25: 139, 26: 132, 27: 126, 28: 124, 29: 132, 30: 122, 31: 122, 32: 120, 33: 119, 34: 120, 36: 116, 47: 145, 48: 144, 50: 140, 54: 140, 79: 136, 80: 132}

# Orbital filling order. A small set of experimentally known exceptions is corrected below.
ORBITALS = [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),
            (4,"s",2),(3,"d",10),(4,"p",6),(5,"s",2),(4,"d",10),(5,"p",6),
            (6,"s",2),(4,"f",14),(5,"d",10),(6,"p",6),(7,"s",2),
            (5,"f",14),(6,"d",10),(7,"p",6)]
EXCEPTIONS = {
24:"[Ar] 3d⁵ 4s¹",29:"[Ar] 3d¹⁰ 4s¹",41:"[Kr] 4d⁴ 5s¹",42:"[Kr] 4d⁵ 5s¹",
44:"[Kr] 4d⁷ 5s¹",45:"[Kr] 4d⁸ 5s¹",46:"[Kr] 4d¹⁰",47:"[Kr] 4d¹⁰ 5s¹",
57:"[Xe] 5d¹ 6s²",58:"[Xe] 4f¹ 5d¹ 6s²",64:"[Xe] 4f⁷ 5d¹ 6s²",
78:"[Xe] 4f¹⁴ 5d⁹ 6s¹",79:"[Xe] 4f¹⁴ 5d¹⁰ 6s¹",
89:"[Rn] 6d¹ 7s²",90:"[Rn] 6d² 7s²",91:"[Rn] 5f² 6d¹ 7s²",
92:"[Rn] 5f³ 6d¹ 7s²",93:"[Rn] 5f⁴ 6d¹ 7s²",96:"[Rn] 5f⁷ 6d¹ 7s²"
}
NOBLE = [(2,"He"),(10,"Ne"),(18,"Ar"),(36,"Kr"),(54,"Xe"),(86,"Rn"),(118,"Og")]

def electron_configuration(z):
    if z in EXCEPTIONS:
        return EXCEPTIONS[z]
    remaining, parts = z, []
    for n, orb, cap in ORBITALS:
        if remaining <= 0:
            break
        count = min(cap, remaining)
        if count:
            parts.append(f"{n}{orb}{count}")
            remaining -= count
    # Compress the preceding noble-gas core for readability.
    for noble_z, symbol in reversed(NOBLE[:-1]):
        if z > noble_z:
            core_parts = []
            rem = noble_z
            for n, orb, cap in ORBITALS:
                if rem <= 0: break
                count = min(cap, rem)
                if count:
                    core_parts.append(f"{n}{orb}{count}")
                    rem -= count
            full = " ".join(parts)
            core = " ".join(core_parts)
            if full.startswith(core):
                rest = full[len(core):].strip()
                return f"[{symbol}] {rest}".strip()
            break
    return " ".join(parts)

def _shell_counts(z):
    cfg = electron_configuration(z)
    if cfg.startswith("["):
        core_symbol = re.match(r"\[(\w+)\]", cfg).group(1)
        core_z = next((n for n, s in NOBLE if s == core_symbol), 0)
        counts = _shell_counts(core_z) if core_z and core_z != z else {}
        rest = cfg.split("]", 1)[1]
    else:
        counts = {}
        rest = cfg

    superscript_map = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
    for n, orb, amount in re.findall(r"(\d)([spdf])([0-9⁰¹²³⁴⁵⁶⁷⁸⁹]+)", rest):
        clean_amount = int(amount.translate(superscript_map))
        counts[int(n)] = counts.get(int(n), 0) + clean_amount
    return counts

def shell_distribution(z):
    counts = _shell_counts(z)
    return " – ".join(str(counts.get(i, 0)) for i in range(1, max(counts.keys(), default=1) + 1))

ELEMENTS = []
for row in RAW:
    z, name, symbol, mass, category, group, period = row
    block = "f-block" if z in list(range(57,72))+list(range(89,104)) else ("s-block" if group in (1,2) or z in (1,2) else ("p-block" if group and group >= 13 else "d-block"))
    ELEMENTS.append({
        "Atomic number": z, "Element": name, "Symbol": symbol, "Atomic mass": mass,
        "Category": category, "Group": group if group else "Not assigned",
        "Period": period, "Block": block, "Valency (common)": VALENCY.get(z, "Variable"),
        "Electron configuration": electron_configuration(z),
        "Shell distribution": shell_distribution(z),
        "Covalent radius": f'{COVALENT_RADIUS_PM[z]} pm' if z in COVALENT_RADIUS_PM else "Reliable value not listed"
    })
BY_NUMBER = {e["Atomic number"]: e for e in ELEMENTS}
BY_SYMBOL = {e["Symbol"].lower(): e for e in ELEMENTS}
BY_NAME = {e["Element"].lower(): e for e in ELEMENTS}

# Polished chemistry-inspired interface.
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root { --ink:#eaf4ff; --muted:#a9bfd2; --cyan:#62e6e0; --violet:#a78bfa; }
.stApp {
 background:
 radial-gradient(circle at 12% 8%, rgba(45,212,191,.16), transparent 26%),
 radial-gradient(circle at 88% 18%, rgba(139,92,246,.20), transparent 28%),
 linear-gradient(135deg,#071522 0%,#0a2031 48%,#11172e 100%);
 color:var(--ink); font-family:'DM Sans',sans-serif;
}
[data-testid="stHeader"] { background:rgba(0,0,0,0); }
.block-container { padding-top:2rem; max-width:1180px; }
h1,h2,h3 {font-family:'Space Grotesk',sans-serif!important;color:#f4fbff!important;}
p, label, .stMarkdown { color:#d5e5f1; }
.hero {
 border:1px solid rgba(133,224,232,.25); border-radius:26px; padding:30px 34px;
 background:linear-gradient(115deg,rgba(15,48,66,.92),rgba(37,34,72,.86));
 box-shadow:0 18px 55px rgba(0,0,0,.24); position:relative; overflow:hidden;
}
.hero:after {content:"⚛";position:absolute;right:35px;top:-28px;font-size:170px;color:rgba(106,231,224,.08);}
.eyebrow {color:#6ce5df;font-weight:800;letter-spacing:3px;font-size:12px;}
.hero h1 {font-size:clamp(32px,5vw,52px);margin:7px 0 8px;line-height:1.05;}
.hero p {font-size:16px;color:#b9cfdf;max-width:700px;margin-bottom:0;}
.glass {
 background:rgba(17,39,57,.78); border:1px solid rgba(157,203,220,.18);
 border-radius:20px; padding:20px; box-shadow:0 10px 32px rgba(0,0,0,.16);
}
.element-tile {
 background:linear-gradient(145deg,rgba(32,75,93,.9),rgba(41,42,81,.92));
 border:1px solid rgba(102,228,222,.3); border-radius:22px; padding:22px;
 min-height:205px; text-align:center; box-shadow:0 14px 35px rgba(0,0,0,.2);
}
.element-number {font-size:13px;color:#9fc4d7;text-align:left;}
.element-symbol {font-family:'Space Grotesk';font-size:76px;font-weight:700;line-height:1.1;color:#70eee4;}
.element-name {font-size:21px;font-weight:700;color:#fff;}
.element-mass {font-size:13px;color:#b8ccdc;margin-top:5px;}
.metric {background:rgba(20,48,66,.82);border:1px solid rgba(133,207,220,.17);padding:15px 17px;border-radius:16px;}
.metric .k {font-size:11px;color:#91b6ca;text-transform:uppercase;letter-spacing:1px;}
.metric .v {font-family:'Space Grotesk';font-size:22px;color:#f4fbff;font-weight:700;margin-top:4px;}
div[data-testid="stTextInput"] input {background:#f2f8fb;color:#102332;border-radius:12px;border:0;padding:13px;}
.stButton button {border-radius:12px;background:linear-gradient(90deg,#4dd6ce,#8b9cfb);color:#071522;border:0;font-weight:800;}
.stButton button:hover {border:0;color:#071522;filter:brightness(1.08);}
[data-testid="stDataFrame"] {border:1px solid rgba(157,203,220,.2);border-radius:14px;overflow:hidden;}
[data-testid="stTabs"] button {color:#bcd3e2!important;}
hr {border-color:rgba(157,203,220,.18);}
small {color:#a9bfd2;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
 <div class="eyebrow">INTERACTIVE CHEMISTRY COMPANION</div>
 <h1>Element Atlas</h1>
 <p>Explore all 118 elements. Search by atomic number, name or symbol and discover their essential properties in one clean, easy-to-use place.</p>
</div>
""", unsafe_allow_html=True)
st.write("")

left, right = st.columns([3,1])
with left:
    query = st.text_input("Search the periodic table", placeholder="Try 26, Fe or Iron …", label_visibility="visible")
with right:
    st.write("")
    st.write("")
    st.caption("118 ELEMENTS • INSTANT LOOKUP")

selected = None
if query.strip():
    q = query.strip().lower()
    if q.isdigit():
        selected = BY_NUMBER.get(int(q))
    else:
        selected = BY_SYMBOL.get(q) or BY_NAME.get(q)
    if selected is None:
        matches = [e for e in ELEMENTS if q in e["Element"].lower() or q in e["Symbol"].lower()]
        if len(matches) == 1:
            selected = matches[0]
        elif matches:
            st.info("Several matches found: " + ", ".join(f'{e["Element"]} ({e["Symbol"]})' for e in matches[:10]))
        else:
            st.warning("No element found. Enter an atomic number from 1 to 118, an element name or its symbol.")

if selected:
    st.markdown(f"""
    <div class="element-tile">
      <div class="element-number">ATOMIC NUMBER {selected['Atomic number']}</div>
      <div class="element-symbol">{selected['Symbol']}</div>
      <div class="element-name">{selected['Element']}</div>
      <div class="element-mass">Relative atomic mass: {selected['Atomic mass']}</div>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    st.markdown("### Element at a glance")
    m1,m2,m3,m4 = st.columns(4)
    metrics = [("CATEGORY",selected["Category"]),("GROUP",selected["Group"]),("PERIOD",selected["Period"]),("BLOCK",selected["Block"])]
    for col,(label,value) in zip([m1,m2,m3,m4],metrics):
        with col:
            st.markdown(f'<div class="metric"><div class="k">{label}</div><div class="v">{value}</div></div>', unsafe_allow_html=True)
    st.write("")
    tab1,tab2,tab3 = st.tabs(["⚛️ Atomic details","🧬 Electronic structure","📘 About the data"])
    with tab1:
        a,b = st.columns(2)
        with a:
            st.markdown('<div class="glass">',unsafe_allow_html=True)
            st.markdown("**Basic properties**")
            st.write(f"**Atomic number:** {selected['Atomic number']}")
            st.write(f"**Element name:** {selected['Element']}")
            st.write(f"**Symbol:** {selected['Symbol']}")
            st.write(f"**Relative atomic mass:** {selected['Atomic mass']}")
            st.write(f"**Chemical category:** {selected['Category']}")
            st.markdown('</div>',unsafe_allow_html=True)
        with b:
            st.markdown('<div class="glass">',unsafe_allow_html=True)
            st.markdown("**Periodic-table position**")
            st.write(f"**Group:** {selected['Group']}")
            st.write(f"**Period:** {selected['Period']}")
            st.write(f"**Block:** {selected['Block']}")
            st.write(f"**Common valency:** {selected['Valency (common)']}")
            st.write(f"**Covalent radius:** {selected['Covalent radius']}")
            st.markdown('</div>',unsafe_allow_html=True)
        st.caption("Valency can vary with the compound and chemical environment. The values shown are common introductory-chemistry values, not an exhaustive list of oxidation states.")
    with tab2:
        st.markdown('<div class="glass">',unsafe_allow_html=True)
        st.markdown("**Electron configuration**")
        st.code(selected["Electron configuration"], language=None)
        st.markdown("**Electrons in each shell**")
        st.markdown(f"### {selected['Shell distribution']}")
        st.caption("Shell distribution is listed from the innermost shell outward (K, L, M, N …).")
        st.markdown('</div>',unsafe_allow_html=True)
    with tab3:
        st.write("Atomic radius depends on how it is measured (covalent, metallic, empirical or van der Waals radius). This app reports a covalent radius only where a value is included; it does not substitute a guessed number when a reliable value is unavailable.")
        st.write("For radioactive and synthetic elements, atomic masses may be shown in square brackets. These represent the mass number of a representative isotope, not a standard atomic weight.")
        st.write("Electron configurations for a few elements are simplified ground-state configurations. Superheavy-element chemistry and some properties remain predicted or experimentally uncertain.")
else:
    st.markdown("### Start exploring")
    st.markdown('<div class="glass">Enter an atomic number, element name or chemical symbol above. For example, search <b>8</b>, <b>O</b> or <b>Oxygen</b>. The element card and its properties will appear instantly.</div>',unsafe_allow_html=True)
    st.write("")
    st.markdown("### Quick picks")
    picks = [1,6,8,11,26,79]
    cols = st.columns(6)
    for col,z in zip(cols,picks):
        e=BY_NUMBER[z]
        with col:
            st.markdown(f'<div class="metric"><div class="k">#{z}</div><div class="v">{e["Symbol"]}</div><div>{e["Element"]}</div></div>',unsafe_allow_html=True)

with st.expander("Browse all 118 elements"):
    df = pd.DataFrame(ELEMENTS)[["Atomic number","Element","Symbol","Atomic mass","Category","Group","Period","Block"]]
    st.dataframe(df, use_container_width=True, hide_index=True, height=420)

st.markdown("---")
st.caption("Element Atlas • Student chemistry project • Use IUPAC and trusted chemistry references for formal academic citation.")
