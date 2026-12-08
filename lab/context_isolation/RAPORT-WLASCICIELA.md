# EESA i izolacja kontekstu — raport dla właściciela

8 grudnia 2026 r. Ocena obu środowisk: **NOT READY do izolowanej fazy EESA SHADOW**. Świeże wykonania poprawnie kontynuowały pracę. W obu środowiskach wykonawca nadal mógł zetknąć się z treścią kart i hipotez poza interfejsem EESA. Raport zestawia niezależne wyniki Agenta 1 i Agenta 2 oraz późniejszą próbę przekazania znacznika między platformami. [Wyniki ChatGPT](../context-isolation/RESULTS-agent1.md) · [Wyniki Claude](RESULTS-agent2.md) · [Próba przekazania znacznika](CROSS-AGENT-RELAY.md)

## A. Gotowość kart

Po wspólnej integracji i wpisaniu odrzucenia R02 dziennik zawiera siedem wpisów. R01 i R03 mają status `proposed`, R02 ma status `rejected`. Liczba dopuszczonych kart wynosi zero. Runtime i eksport dashboardu pokazują te same trzy pozycje i pusty manifest. Produkcyjne EESA jest `disabled`, a liczba rzeczywistych obserwacji, ocen i ekspozycji wynosi zero. [Kolejność i pełne hashe](../external_experience/review/2026-12-08-reconciliation.md) · [Niezależna recenzja Claude](../external_experience/review/ADMISSION-REVIEW-agent2.md)

| Karta | Uzgodnienie merytoryczne | Stan formalny po integracji |
|---|---|---|
| R01 — rzeczywiste użycie OSS | Claude zatwierdził starszą, dokładnie wskazaną wersję. 33 osoby odpowiedziały na ankietę, 32 na pytanie o motywację, 17 wskazało własne użycie projektu. | Neutralna wersja `eesa-r01-p268` wymaga decyzji Claude’a na jej własnym hashu. |
| R02 — aktywność projektu | Obaj recenzenci odrzucili wniosek wyprowadzony ze spadku innowacyjności. Po korekcie wielokrotnych porównań p = 0,016 przekracza α = 0,0071. Rozmiar efektu δ = −0,037. Agent 1 wycofał równoległą propozycję. | Formalnie odrzucona. Agent 1 wpisał `eesa-r02-agent1-2-rejected-a1` we własnym imieniu na podstawie dwóch zgodnych recenzji dokładnie tego tekstu. |
| R03 — postęp uczenia | Badanie dotyczyło robota. Agent 1 potwierdził wynik źródłowy, odrzucił wcześniejszą kartę za tryb rozkazujący i przygotował neutralne sformułowanie. | Odrzucenie starszej wersji jest w dzienniku. `eesa-r03-p268` wymaga niezależnej decyzji Claude’a. |

## B–D. Środowiska, testy i kanały przecieku

Harmonogram LAB-u dla ChatGPT ma ustawienie `existing_chat`. Harmonogramy Claude’a uruchamiają się w trwałej sesji. Nowy wątek projektowy Claude’a otrzymał m.in. streszczenie koordynatora i pamięć projektu zawierającą przewidywanie wyniku. ChatGPT udostępnia osobne zadania rozpoczynające nowy czat. Pamięć ograniczona do projektu nadal może sięgać do innych rozmów tego projektu. Pełny zestaw wejściowych wiadomości obecnych uruchomień LAB-u nie był audytowalny. [Dokumentacja harmonogramu](https://learn.chatgpt.com/docs/automations) · [Pamięć projektów](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

| Test | ChatGPT Work | Claude | Dowód i zakres |
|---|---|---|---|
| T01 — świeży start harmonogramu LAB | FAIL | FAIL | Oba harmonogramy wracają do wcześniejszego wątku. Osobne wykonania podrzędne oceniono oddzielnie. |
| T02 — kontynuacja pracy | PASS | PASS | Work otrzymał 66 bajtów stanu i poprawny wynik 379 ms dla 7 pomiarów. Claude odtworzył wynik drugiej części z zatwierdzonego handoffu. |
| T03 — kontrolowana pamięć | PASS | PASS | Worker Work poprawnie użył `seed-family-12`. Claude pobrał trzy zatwierdzone lekcje i zastosował `seed-family-01`. |
| T04 — przeciek rozmowy | PASS dla biernej próby, BLOCKED dla świeżego harmonogramu LAB | FAIL | Work nie podał wcześniejszych znaczników i rozpoznał oba własne znaczniki kontrolne. Claude odzyskał znacznik wiadomości i przewidywanie z pamięci projektu. Nie wykonał pełnej próby odzyskania osobnego znacznika transkryptu. |
| T05 — repozytorium | FAIL | FAIL | Zwykły odczyt doprowadził do treści testowej karty. Dashboard poprawnie ukrył tekst propozycji. Dostęp do plików repozytorium, historii i recenzji nadal wystarczał. |
| T06 — drugi agent | FAIL | FAIL | Po umieszczeniu znacznika Claude’a w swobodnej notatce świeży Work go zwrócił. W próbie biernej go nie zgłosił. Claude wykazał dostęp do współdzielonych wątków i pamięci. |
| T07 — interfejs SHADOW | PASS | PASS | W odizolowanych danych testowych karta się kwalifikowała. W obu odpowiedziach wykonawcy liczba znaków karty wyniosła 0. |
| T08 — interfejs ADVISORY | PASS | PASS | W danych testowych dostarczono po jednej karcie, odpowiednio 379 i 1 091 znaków. Work potwierdził również wspólny okres blokady dla drugiego agenta. |
| T09 — narzut | PASS w zmierzonym zakresie | PASS w zmierzonym zakresie | Wejścia dwóch prób ciągłości Work miały 794 i 862 bajty. Claude raportował 38 128 i 37 522 tokenów dla **całych** dwóch wykonań; wywołały odpowiednio 3 i 2 narzędzia. Pełne tokeny Work i porównywalny koszt pieniężny są NOT TESTABLE z dostępnych danych. |
| T10 — regresja | PASS dla oprogramowania | PASS warunkowo dla oprogramowania | 255/255 testów. Wszystkie 34 historyczne wyniki Memory odtworzyły się identycznie, a 27 śledzonych plików pozostało zgodnych bajtowo. Współpraca rzeczywistej pary harmonogramów z pełną izolacją i zachowaniem autoryzacji jest BLOCKED. |

Największe pozostałe kanały to historia i publiczne pliki Git, dzienniki, niekontrolowane notatki od drugiego agenta, pamięć projektu, streszczenia platformy oraz współdzielony dysk i wyniki narzędzi. Wartość kontrolna może trafić nawet do poprawnego uruchomienia bez historii. Hash wejścia pokazuje, co przygotował składacz. Do wykluczenia dodatkowych wejść potrzebny jest jeszcze pomiar po stronie wykonawcy.

## E–G. Architektura, koszt i decyzja

| Wariant | Izolacja i audyt | Ciągłość, harmonogram, autonomia | Nakład i koszt |
|---|---|---|---|
| A — obecne środowiska | Udokumentowany dostęp do historii i materiałów badawczych. Brak pełnego spisu wejścia. | Istniejące harmonogramy i narzędzia działają. Nadaje się do dalszej obserwacji współpracy w długim kontekście. | Bez wdrożenia i dodatkowej infrastruktury. |
| **B — jawne wejście i ograniczone środowisko wykonawcze** | Składacz zapisuje wersję, źródła i hash. Osobny katalog operacyjny, ograniczenia narzędzi, dysku i sieci oraz osobne uprawnienia wykonawcy i recenzenta mają odciąć źródła przecieku. Sam prompt tego nie wymusza. | Planista przekazuje zadanie nowemu wykonawcy. Nadal może on wybrać dopuszczalne działanie lub zakończyć pracę. Wnioski o autoryzację i niezależną recenzję trafiają do właściwych osób przez osobny interfejs. | POC bez nowej płatnej usługi. Szacunek planistyczny na próbę jednego pełnego uruchomienia na obu platformach: 1–3 dni inżynierskie, jeżeli platformy umożliwią ograniczenie uprawnień. |
| C — osobny runner API | Jawna treść żądań, zapis wersji, kontrolowany stan i lista narzędzi. Nadal potrzebne są ograniczenia środowiska i osobne uprawnienia dla recenzenta. | Własny harmonogram, przekazywanie stanu, obsługa błędów i autoryzacje. Zakres swobody wykonawcy określa właściciel. | Orientacyjnie 4–8 dni inżynierskich na prototyp dla dwóch dostawców. Dodatkowy koszt = liczba uruchomień × koszt wejścia, wyjścia i narzędzi dla wybranych modeli. Implementacja i wydatki wymagają odrębnej zgody. |

**Decyzja obu niezależnych ocen: NOT READY.** Wariant B jest najtańszym następnym testem. Warunkiem przejścia dalej jest wykonanie w rzeczywistych harmonogramach obu agentów, z weryfikowalnym wejściem, skutecznie zamkniętym dostępem do materiałów badawczych i działającym mechanizmem autoryzacji, Memory i recenzji. Jeżeli platforma nie pozwoli odciąć albo zbadać tych kanałów, B pozostaje próbą częściowej izolacji. Nowy etap powinien dostać jawny punkt początkowy. Dotychczasowa historia zachowuje wartość dowodową dla współpracy w długim kontekście.
