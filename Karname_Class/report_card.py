HADEAGHAL_NOMRE = 0
HADEAKSAR_NOMRE = 20
ARZ = 40


def esm_dorost_ast(matn):
    """barresi mikonad esm faghat harf va fasele bashad"""
    if matn != "" and matn.replace(" ", "").isalpha():
        return True
    return False


def gereftan_nomre(payam):
    """ta vaghti nomre sahih bein 0 ta 20 nabashad miporsad"""
    while True:
        voroodi = input(payam).strip()
        if voroodi.isdecimal():
            adad = int(voroodi)
            if HADEAGHAL_NOMRE <= adad <= HADEAKSAR_NOMRE:
                return adad
        print("Please enter a whole number between 0 and 20.")


def rotbe(miangin):
    """nomre harfi ra bar asas miangin barmigardanad"""
    if miangin >= 17:
        return "A"
    elif miangin >= 14:
        return "B"
    elif miangin >= 10:
        return "C"
    else:
        return "F"


def chap_karname(karname, tedad, majmoo_nomreha, ghabool_ha, behtarin_esm, behtarin_miangin, tedad_a, tedad_b, tedad_c, tedad_f):
    miangin_kelas = round(majmoo_nomreha / (tedad * 3), 2)

    print()
    print(" REPORT CARD ".center(ARZ, "="))
    print(f"{'Name':<18}{'Average':>10}{'Grade':>10}")
    print("-" * ARZ)
    print(karname, end="")
    print("-" * ARZ)
    print(f"{'Students':<20}: {tedad}")
    print(f"{'Class average':<20}: {miangin_kelas}")
    print(f"{'Best student':<20}: {behtarin_esm} ({behtarin_miangin:.2f})")
    print(f"{'Passed':<20}: {ghabool_ha}")
    print(f"{'A / B / C / F':<20}: {tedad_a} / {tedad_b} / {tedad_c} / {tedad_f}")
    print("=" * ARZ)


def main():
    karname = ""
    tedad = 0
    majmoo_nomreha = 0
    ghabool_ha = 0
    behtarin_esm = ""
    behtarin_miangin = -1
    tedad_a = 0
    tedad_b = 0
    tedad_c = 0
    tedad_f = 0

    print(" Class Report Card ".center(ARZ, "="))

    while True:
        esm = input("Student name: ").strip()
        if esm == "end" or esm == "END":
            break

        if esm_dorost_ast(esm) == False:
            print("Use letters and spaces only.")
            continue

        esm = esm.title()

        nomre1 = gereftan_nomre("Score 1 (0-20): ")
        nomre2 = gereftan_nomre("Score 2 (0-20): ")
        nomre3 = gereftan_nomre("Score 3 (0-20): ")

        miangin = round((nomre1 + nomre2 + nomre3) / 3, 2)
        harf = rotbe(miangin)

        print(f"{esm}: average = {miangin:.2f}, grade = {harf}")

        karname += f"{esm[:16]:<18}{miangin:>10.2f}{harf:>10}\n"

        tedad = tedad + 1
        majmoo_nomreha += nomre1 + nomre2 + nomre3

        if miangin >= 10:
            ghabool_ha += 1

        if miangin > behtarin_miangin:
            behtarin_miangin = miangin
            behtarin_esm = esm

        if harf == "A":
            tedad_a = tedad_a + 1
        elif harf == "B":
            tedad_b = tedad_b + 1
        elif harf == "C":
            tedad_c += 1
        else:
            tedad_f += 1

    if tedad == 0:
        print("No students were recorded.")
    else:
        chap_karname(karname, tedad, majmoo_nomreha, ghabool_ha, behtarin_esm, behtarin_miangin, tedad_a, tedad_b, tedad_c, tedad_f)


main()
