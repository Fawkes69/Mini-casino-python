import random
import os

if os.path.exists("baccarat.TXT" and "blackjack.TXT" and "lotto.TXT" and "ruletka.TXT"):
    print("Wszystko dziala poprawnie")
else:
    print("Uwaga blad wczytywannia plikow. Nie wszystko moze dzialac poprawnie")
print(
    "Projek powstal w celach edukacyjnych i nie promuje w zadnym stopniu gier hazardowych. Hazard moze uzalezniac, "
    "graj odpowiedzialnie"
)


def menu():
    """Proste menu z ktorego mozna sie dostac do dowolnej opcji lub zakonczc dzialanie programu.
    Przed jego uruchomieniem program wyswietla czy wszystko zostalo pomyslnie wgrane"""
    while True:
        print("Witamy w symulatorze hazardowym wybierz opcje gry z menu poniżej")
        print(
            "1 - Blackjack    2 - Lotto   3 - Baccarat     4 - Ruletka    5 - Zasady poszczególnych gier    6 - Wyjscie"
        )
        try:
            Gamemode = int(input("Wybierz punkt destynacji "))
        except ValueError:
            print(
                "Wykryto probe zawieszenia systemu. Program dla dobra ogolu konczy dzialanie "
            )
            exit()
        match Gamemode:
            case 1:
                blackjack()
            case 2:
                lotto()
            case 3:
                baccarat()
            case 4:
                rullete()
            case 5:
                rules()
            case 6:
                exit()


def blackjack():
    def BJcreate_deck():
        """Mechanika tworzaca talie gracza i krupiera"""
        values = [
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "8",
            "9",
            "10",
            "Jopek",
            "Krolowa",
            "Krol",
            "As",
        ]
        deck = [{"Karta": value} for value in values]
        random.shuffle(deck)
        return deck

    def BJcalculate_score(hand):
        """Kalkulator wyniku poszczegolnego gracza"""
        score = 0
        num_aces = 0
        for card in hand:
            if card["Karta"] in ["Jopek", "Krolowa", "Krol"]:
                score += 10
            elif card["Karta"] == "As":
                num_aces += 1
                score += 11
            else:
                score += int(card["Karta"])
        while score > 21 and num_aces:
            score -= 10
            num_aces -= 1
        return score

    def show_cards(hand, player_name):
        """Mechanika pokazujaca karty gracza i jedna karte krupiera"""
        if player_name == "Karty krupiera":
            print("Karty krupiera")
            for card in hand[1:]:
                print(f"{card['Karta']}")
        else:
            print(f"{player_name}")
            for card in hand:
                print(f"{card['Karta']}")

    def Main_blackjack():
        """glowny skrypt blackjacka"""
        while True:
            deck = BJcreate_deck()
            player_hand = [deck.pop(), deck.pop()]
            dealer_hand = [deck.pop(), deck.pop()]
            show_cards(player_hand, "Twoje karty")
            show_cards(dealer_hand, "Karty krupiera")
            while True:
                try:
                    action = int(input("1 - Dobieram 2 - Pasuje"))
                except ValueError:
                    print(
                        "Probowales oszukiwac. Wracasz do menu glownego. Pomysl czy bylo warto"
                    )
                    break
                if action == 1:
                    player_hand.append(deck.pop())
                    show_cards(player_hand, "Twoje karty")
                    player_score = BJcalculate_score(player_hand)
                    if player_score > 21:
                        print("Przegrales. Wiecej szczescia nastepnym razem")
                        return
                elif action == 2:
                    break
            while BJcalculate_score(dealer_hand) < 17:
                dealer_hand.append(deck.pop())
            show_cards(dealer_hand, "Karty krupiera")
            player_score = BJcalculate_score(player_hand)
            dealer_score = BJcalculate_score(dealer_hand)
            print(dealer_score, "Wynik krupiera")
            print(player_score, "Twoj wynik")
            if dealer_score > 21 or player_score > dealer_score:
                print("Wygrales!")
            elif player_score < dealer_score:
                print("Przegrales. Moze nastepnym razem sie uda")
            else:
                print("Remis")
            print("Chcesz grac dalej?")
            try:
                BJend = int(input("1 - Tak 2 - Nie"))
            except ValueError:
                print("Nieprawidlowa wartosc. Wracam do menu glownego")
                break
            if BJend == 1:
                print(" ")
            elif BJend == 2:
                break

    Main_blackjack()


def lotto():
    """Skrypt lotto. Skrypt zawiera zabezpieczenie przed powtarzalnoscia wylosowanych liczb"""
    while True:
        Lresault = random.sample(range(1, 49), 6)
        Luser_final = []
        for Llooop in range(6):
            try:
                Luser = int(
                    input(
                        "Wpisz swoje szczesliwe liczby. Pamietaj ze gra toczy sie w liczbach miedzy 1 a 49 "
                    )
                )
            except ValueError:
                print(
                    "Probowales oszukac system. Zastanow sie czy zrobiles w porzadku i wybierz jedna z opcji w menu"
                )
                break
            Luser_final.append(Luser)
        if len(Luser_final) != 6:
            break
        Lwin = [i for i in Lresault if i in Luser_final]
        print(Lresault, " Oto wyniki dzisiejszego losowania")
        print(Luser_final, " A to sa twoje liczby")
        if len(Lwin) == 6:
            print("Gratulacje rozbiles bank")
        elif len(Lwin) == 0:
            print("Niestety. Wiecej szczescia nastepnym razem")
        elif 6 > len(Lwin) > 0:
            print(
                f"Calkiem niezle trafiles",
                len(Lwin),
                "z 6 liczb. Moze kiedys zgarniesz cala pule",
            )
        print("Gramy jeszcze raz?")
        Lchoose = int(input("1 - Tak 2 - Nie"))
        if Lchoose == 1:
            print(" ")
        elif Lchoose == 2:
            break


def baccarat():
    """Skrypt posiada wiele podobienstw co skrypt blackjack.
    System tutaj rownierz widzi co zrobil gracz i w miare mozliwosci stara sie wygrac.
    """
    while True:

        def BCcards_deck():
            # System kart taki sam jak w grze blackjack
            values = [
                "2",
                "3",
                "4",
                "5",
                "6",
                "7",
                "8",
                "9",
                "10",
                "Jopek",
                "Krolowa",
                "Krol",
                "As",
            ]
            Deck = [{"Karta": value} for value in values]
            random.shuffle(Deck)
            return Deck

        def BCscore_calculator(hand):
            """Zmodyfikowany system liczenia kart zgodny z zasadami gry"""
            score = 0
            for card in hand:
                if card["Karta"] in ["10", "Jopek", "Krolowa", "Krol"]:
                    score += 0
                elif card["Karta"] == "As":
                    score += 1
                else:
                    score += int(card["Karta"])
            if score > 9:
                score -= 10
            return score

        while True:
            deck = BCcards_deck()
            BCuser = [deck.pop(), deck.pop()]
            BCcomputer = [deck.pop(), deck.pop()]
            print(BCcomputer, "to sa karty krupiera")
            print(BCuser, "to sa twoje karty")
            print("Chcesz dobrac karte?")
            try:
                BCchoose = int(input("1 - dobieram 2 - pasuje"))
            except ValueError:
                print("Probowales oszukac program. Zastanow sie czy bylo warto")
                break
            if BCchoose == 1:
                BCuser.append(deck.pop())
                print(f"Dobrales,{BCuser[2]}")
                break
            elif BCchoose == 2:
                break
        if BCscore_calculator(BCcomputer) < 7 and BCscore_calculator(BCuser) < 9:
            BCcomputer.append(deck.pop())
            print("Krupier dobral", BCcomputer[2])
        user_score = BCscore_calculator(BCuser)
        dealer_score = BCscore_calculator(BCcomputer)
        print(f"{dealer_score}, To jest wynik krupiera")
        print(f"{user_score}, To jest twoj wynik")
        if user_score > dealer_score:
            print("Gratulacje wygrales")
        elif user_score == dealer_score:
            print("Remis")
        elif user_score < dealer_score:
            print("Niestety przegrales")
        print("Chcesz grac dalej?")
        try:
            BCend = int(input("1 - Tak 2 - Nie"))
        except ValueError:
            print("Nieprawidlowa wartosc. Wracam do menu glownego")
            break
        if BCend == 1:
            print(" ")
        elif BCend == 2:
            break


def rullete():
    """Bardzo prosty skrypt.
    Co ciekawe wynik jest losowany przed wpisaniem przez gracza na jaki kolor stawia :D
    """
    while True:

        def RL_color():
            if RL_computer_color == 1:
                print("Wylosowany kolor to zielony")
            elif RL_computer_color == 2:
                print("Wylosowany kolor to czerwony")
            elif RL_computer_color == 3:
                print("Wylosowany kolor to czarny")

        RL_computer_color = 0
        print("Na jaki kolor stawiasz")
        RLwin = random.uniform(0.00, 100)
        if 0 >= RLwin >= 2.70:
            RL_computer_color += 1
        elif 2.71 >= RLwin >= 51.35:
            RL_computer_color += 2
        elif RLwin >= 51.36:
            RL_computer_color += 3
        try:
            RL_player_color = int(input("1 - Zielony 2 - Czerwony 3 - Czarny "))
        except ValueError:
            print("Chyba nie zrozumiales zasad. Wroc do nas jak zrozumiesz o co chodzi")
            break
        RL_color()
        if RL_computer_color == RL_player_color:
            print("Gratulacje wygrales")
        else:
            print("Niestety nie wygrales")
        print("Chcesz grac dalej?")
        try:
            RLend = int(input("1 - Tak 2 - Nie"))
        except ValueError:
            print("Nieprawidlowa wartosc. Wracam do menu glownego")
            break
        if RLend == 1:
            print(" ")
        elif RLend == 2:
            break


def rules():
    """Menu posiadajace taka sama zasade dzialania co menu glowne.
    Kazda z pozycji wczytuje plik tekstowy z lokalizacji projektu
    ktory jest nastepnie wyswietlany w formie odczytu"""

    def RUblackjack():
        with open("blackjack.TXT", "r") as BJrules:
            print(BJrules.read())

    def RUlotto():
        with open("lotto.TXT", "r") as LOrules:
            print(LOrules.read())

    def RUBaccarat():
        with open("baccarat.TXT", "r") as BArules:
            print(BArules.read())

    def RURulette():
        with open("ruletka.TXT", "r") as RUrules:
            print(RUrules.read())

    while True:
        print("")
        print("O jakiej grze chcialbys sie dowiedziec wiecej")
        try:
            RUoptions = int(
                input(
                    "1 - Blackjack, 2 - Lotto 3 - Baccarat 4 - Ruletka 5 - Powrót do menu głównego"
                )
            )
        except ValueError:
            print("Nieprawidlowa wartosc. Wracam do menu glownego")
            break
        match RUoptions:
            case 1:
                RUblackjack()
            case 2:
                RUlotto()
            case 3:
                RUBaccarat()
            case 4:
                RURulette()
            case 5:
                break


menu()
