import streamlit as st


def _render_home():
    st.title("Voorbereid voorgaan")
    st.markdown("*Een preek die raakt, begint bij wie er zit*")
    st.markdown(
        "VoorbereidVoorgaan.nl helpt predikanten en voorgangers bij het voorbereiden van een kerkdienst. "
        "U geeft op voor welke gemeente, op welke plek en op welke datum u voorgaat. Het platform haalt de "
        "lezingen op, zoekt gegevens over de wijk en de gemeente en maakt analyses die u helpen de "
        "Bijbeltekst te verbinden met het leven van de mensen in de kerk. Het platform is nog experimenteel."
    )
    st.caption("Een initiatief van Jan-Jaap Gobius du Sart en Wim Otte, zonder winstoogmerk.")

    st.divider()
    st.subheader("Wat het platform doet")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**Wie er in de kerk zit**")
        st.markdown(
            "Het platform zoekt cijfers op over de wijk, zoals leeftijdsopbouw, opleiding, inkomen en "
            "verkiezingsuitslagen, en kijkt naar het profiel van uw gemeente. Zo krijgt u een beeld van de "
            "mensen voor wie u preekt."
        )
    with col2:
        st.markdown("**Homiletische tradities**")
        st.markdown(
            "U kunt een preekschets laten maken in de stijl van een homileet, zoals Lowry, Buttrick, "
            "Brueggemann, Rutledge, Noordmans of Sölle. Daarnaast zijn er exegetische en theologische "
            "analyses van de lezingen."
        )
    with col3:
        st.markdown("**U houdt de regie**")
        st.markdown(
            "U kiest zelf welke analyses u laat maken. Elke uitkomst kunt u aanpassen of verwijderen "
            "voordat een volgende analyse erop voortbouwt."
        )

    st.divider()
    st.info(
        "**Disclaimer.** Wat VoorbereidVoorgaan.nl oplevert, is materiaal voor uw eigen voorbereiding. "
        "De verantwoordelijkheid voor de preek ligt bij u als voorganger: inhoudelijk, theologisch en "
        "pastoraal. Uw eigen studie, gebed en kennis van de gemeente blijven de basis."
    )

    st.subheader("Aanmelden als tester")
    st.markdown(
        "VoorbereidVoorgaan.nl is nog in een vroege testfase. U kunt zich vrijblijvend registreren en als "
        "tester helpen het platform te verbeteren. Onderdelen kunnen in deze periode nog veranderen."
    )
    # Voor reeds ingelogde gebruikers (api_handler aanwezig in session_state)
    # vervangen we de inlog-/registreerknoppen door één 'Naar dashboard'-knop.
    # Anders zou een ingelogde gebruiker die via deze landingpage komt opnieuw
    # door een login-flow moeten — onnodig en verwarrend, omdat de sessie al
    # actief is. De auth-check `'api_handler' in st.session_state` is dezelfde
    # die main.py gebruikt om tussen de auth- en gast-navigatielijst te kiezen.
    if 'api_handler' in st.session_state:
        if st.button("Naar dashboard", type="primary", use_container_width=True):
            st.switch_page(
                f"{st.session_state['page_navigation_dir']}/analyses/dashboard.py"
            )
    else:
        # Twee losse knoppen voor gasten: een primaire knop voor inloggen (de
        # meest voorkomende actie voor reeds uitgenodigde gebruikers) en een
        # secundaire knop naar de registratiepagina voor wie nog geen account
        # heeft.
        col_login, col_register = st.columns([1, 1])
        with col_login:
            if st.button("Inloggen", type="primary", use_container_width=True):
                st.switch_page(f"{st.session_state['page_navigation_dir']}/login.py")
        with col_register:
            if st.button("Registreren", type="secondary", use_container_width=True):
                st.switch_page(f"{st.session_state['page_navigation_dir']}/register.py")


def _render_over_ons():
    st.header("Over ons")
    st.markdown(
        "VoorbereidVoorgaan.nl is opgezet door een softwareontwikkelaar en een predikant die ook onderzoeker "
        "is. Allebei denken ze dat een preek beter landt als de predikant de hoorders kent, en dat taalmodellen "
        "daarbij kunnen helpen als je ze zorgvuldig inzet."
    )

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.subheader("Jan-Jaap Gobius du Sart")
        st.caption("Technisch architect · Ondernemer · CGK")
        st.markdown(
            "Jan-Jaap is professioneel softwareontwikkelaar, fiscaal jurist en ondernemer. Als technisch "
            "architect van VoorbereidVoorgaan.nl heeft hij het systeem ontworpen en gebouwd: van de "
            "infrastructuur tot de integratie van databronnen en taalmodellen."
        )
        st.markdown(
            "Hij is lid van de Christelijke Gereformeerde Kerken (CGK). De overtuiging dat prediking mensen "
            "werkelijk kan bereiken, vormt de drijfveer voor de technische investering die dit platform vergt."
        )
    with col2:
        st.subheader("Wim Otte")
        st.caption("Predikant · Onderzoeker · PKN")
        st.markdown(
            "Wim is PKN-predikant en universitair hoofddocent klinische epidemiologie aan de Universiteit "
            "Utrecht. In zijn onderzoek werkt hij met predictiemodellen en generatieve modellen. Voor dit "
            "platform heeft hij de databronnen en taalmodellen opgezet."
        )
        st.markdown(
            "Als voorganger kent hij de wekelijkse preekvoorbereiding uit eigen ervaring."
        )

    st.subheader("Waarom dit project?")
    st.markdown(
        "Predikanten steken veel tijd in hun voorbereiding, en toch sluit een preek niet altijd aan bij de "
        "gemeente. Wat gemeenteleden in het dagelijks leven bezighoudt, is lastig na te gaan, en de "
        "homiletische literatuur ligt verspreid over veel boeken en tradities. VoorbereidVoorgaan.nl brengt "
        "die twee samen, zodat u er tijdens de voorbereiding direct mee kunt werken."
    )

    st.subheader("Zonder winstoogmerk")
    st.markdown(
        "Gebruikers betalen de kosten van het platform, zonder winstopslag. We werken zonder externe "
        "investeerder en zonder advertenties, en we gebruiken uw gegevens niet voor commerciële doeleinden."
    )


def _render_methode():
    st.header("Methodische achtergrond")

    st.subheader("Kernvraag")
    st.markdown(
        "Waar hebben voorgangers behoefte aan als ze een dienst voorbereiden? Dat verschilt per predikant, "
        "maar er zijn wel terugkerende patronen. Op die patronen hebben we het systeem gebouwd."
    )

    st.subheader("Preken die vragen beantwoorden die niemand stelt")
    st.markdown(
        "Aan het begin van de twintigste eeuw stelde de Duitse homileticus Friedrich Niebergall (1866-1932) "
        "vast dat veel preken vragen beantwoorden die niemand stelt. Zulke preken kunnen theologisch en "
        "exegetisch degelijk zijn en toch niet aankomen, omdat ze weinig raken aan wat gemeenteleden "
        "bezighoudt."
    )
    st.markdown(
        "Homiletici hebben daar sindsdien veel over geschreven, en het probleem bestaat nog steeds. Gegevens "
        "over een wijk of dorp zijn er wel, maar ze liggen verspreid en worden zelden zo samengebracht dat "
        "een predikant er bij de voorbereiding iets mee kan."
    )

    st.subheader("De twee werelden")
    st.markdown("Een preek brengt twee werelden bij elkaar:")
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        st.markdown("**De wereld van de hoorder**")
        st.markdown(
            "Wie zijn de mensen die zondag bij elkaar komen? Waar maken ze zich zorgen over, met welke "
            "levensvragen lopen ze rond, wat is hun culturele achtergrond? Wat speelt er in hun buurt?"
        )
    with col2:
        st.markdown("**De wereld van de tekst**")
        st.markdown(
            "Wat zegt de Bijbeltekst in haar literaire, historische en canonieke context? Welke "
            "theologische claims doet zij? Hoe heeft de kerk door de eeuwen heen met deze tekst geworsteld?"
        )
    st.markdown(
        "VoorbereidVoorgaan.nl besteedt de meeste aandacht aan de wereld van de hoorder, omdat die informatie "
        "voor de meeste voorgangers het moeilijkst te vinden is."
    )

    st.subheader("Homiletische tradities")
    st.markdown("De preekschetsen en analyses bouwen onder meer voort op deze homileten:")

    tradities = [
        ("Eugene Lowry", "de preek als verhaal dat een spanning opbouwt en oplost"),
        ("David Buttrick", "hoe beelden en stappen in een preek bij de hoorder binnenkomen"),
        ("Walter Brueggemann", "profetische verbeelding en de ontregelende kracht van Bijbelse taal"),
        ("Fleming Rutledge", "kruis, verzoening en gerechtigheid als fundament van de prediking"),
        ("Oepke Noordmans", "de radicaliteit van de genade, vanuit de Nederlandse theologie"),
        ("Dorothee Sölle", "politieke theologie en de stem van wie lijdt"),
    ]
    for naam, omschrijving in tradities:
        st.markdown(f"- **{naam}**: {omschrijving}")
    st.markdown("Er zijn meer stijlen beschikbaar, onder andere die van Jüngel, Peterson en Zornberg.")

    st.subheader("Gegevens over de omgeving")
    st.markdown(
        "Tijdens een analyse zoekt het systeem openbare bronnen op over de omgeving van de kerk. Bij elk "
        "cijfer staat de bron en het jaar waarop het betrekking heeft."
    )
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**Demografie**")
        st.markdown(
            "Cijfers van het CBS en AlleCijfers.nl per wijk of buurt: leeftijdsopbouw, huishoudens, "
            "opleidingsniveau, inkomen en migratieachtergrond."
        )
    with col2:
        st.markdown("**Mentaliteit**")
        st.markdown(
            "Het Mentality-model van Motivaction deelt Nederland in acht groepen in, naar waarden en "
            "levensstijl. De cijfers per wijk zijn niet openbaar. Het systeem schat daarom uit de demografie "
            "welke groepen in de wijk en in de gemeente waarschijnlijk sterk vertegenwoordigd zijn."
        )
    with col3:
        st.markdown("**Stemgedrag**")
        st.markdown(
            "Uitslagen van gemeenteraads- en Tweede Kamerverkiezingen, onder meer van de Kiesraad, laten "
            "zien welke politieke voorkeuren er in de omgeving leven."
        )

    st.subheader("Kwaliteitsbewaking")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**Red team**")
        st.markdown(
            "Als u zelf een preek hebt geschreven, kunt u die laten doorlichten door vijf kritische stemmen "
            "uit verschillende theologische en filosofische hoeken. Zij wijzen op blinde vlekken, gaten in "
            "de redenering en zinnen die pastoraal verkeerd kunnen vallen. Daarnaast zijn er negen andere "
            "vormen van feedback op uw preek."
        )
    with col2:
        st.markdown("**Feedback**")
        st.markdown(
            "Bij elk onderdeel van een analyse kunt u een cijfer en een toelichting geven. Die feedback "
            "gebruiken we om het systeem te verbeteren."
        )
    with col3:
        st.markdown("**Bronnen**")
        st.markdown(
            "De Bijbelteksten komen uit een eigen database, en cijfers over de omgeving krijgen een "
            "bronvermelding. Klopt er toch iets niet, dan kunt u de uitkomst aanpassen of het taalmodel "
            "extra informatie geven voordat u verdergaat."
        )

def _render_werkwijze():
    st.header("Werkwijze")
    st.markdown(
        "U hoeft maar weinig in te vullen om een uitgebreide set analyses te krijgen. Hieronder staan de "
        "stappen."
    )

    # Korte verwijzing naar het YouTube-kanaal met instructievideo's. Geplaatst
    # boven de stappen zodat gebruikers die liever kijken dan lezen meteen
    # weten dat die optie bestaat. Eén externe link volstaat – we sluiten
    # specifieke video's niet in (geen iframe), zodat de pagina licht blijft
    # en het kanaal als één bron kan groeien.
    st.info(
        "📺 **Liever kijken?** Op het YouTube-kanaal "
        "[VoorbereidVoorgaan](https://www.youtube.com/@VoorbereidVoorgaan) "
        "staan korte instructievideo's, onder meer over inloggen, het aanmaken van een "
        "kerkdienstanalyse en het exporteren naar Word."
    )

    st.markdown("#### Stap 1: registreren")
    st.markdown(
        "Maak een account aan via de knop 'Registreren' op de startpagina."
    )

    st.markdown("#### Stap 2: invoer")
    st.markdown("U voert drie gegevens in:")
    st.markdown(
        "- **Locatie**: de plaats of wijk waar uw kerk staat\n"
        "- **Gemeente**: de kerkelijke gemeente waarvoor u de dienst voorbereidt\n"
        "- **Datum**: de datum van de dienst\n\n"
        "Met deze gegevens haalt het systeem de lezingen uit het leesrooster op, in de Bijbelvertaling die "
        "u kiest. U kunt ook eigen lezingen opgeven."
    )

    st.markdown("#### Stap 3: analyses")
    st.markdown("Daarna kiest u welke analyses u wilt laten maken, bijvoorbeeld:")
    st.markdown(
        "- Een profiel van de gemeente en de omgeving\n"
        "- Demografische en sociaal-culturele duiding\n"
        "- Exegetische aantekeningen bij de perikoop\n"
        "- Homiletische tradities die bij deze tekst passen\n"
        "- Suggesties voor de focus en de opbouw van de preek\n"
        "- Theologische aandachtspunten\n"
        "- Pastorale lijnen\n"
        "- Bijzondere perspectieven, zoals receptiegeschiedenis, ecologie of politiek\n\n"
        "Een onderdeel is meestal binnen 1 tot 3 minuten klaar."
    )

    st.markdown("#### Stap 4: werken met de uitkomsten")
    st.markdown(
        "U bouwt de set analyses stap voor stap zelf op en kiest daaruit wat u bruikbaar vindt voor uw "
        "eigen preek. De verantwoordelijkheid voor de preek, inhoudelijk, theologisch en pastoraal, ligt "
        "bij u als voorganger."
    )

    st.divider()
    st.subheader("Kosten en betaling")
    st.markdown(
        "U betaalt alleen wat het maken van de analyses werkelijk kost, vooral de kosten van de taalmodellen "
        "en de gekoppelde databronnen. Er is geen abonnement. Testgebruikers krijgen een tegoed van twintig "
        "euro om het systeem vrijblijvend uit te proberen."
    )
    st.info(
        "**Praktische informatie**\n\n"
        "- **Wachttijd**: meestal 1 tot 3 minuten per onderdeel\n"
        "- **Uitkomst**: tientallen analyses, te lezen in de browser en te exporteren naar Word\n"
        "- **Leesrooster**: standaard het Oecumenisch Leesrooster, eigen lezingen kan ook\n"
        "- **Bijbelvertaling**: standaard de NBV21; ook de Bijbel in Gewone Taal, de Herziene "
        "Statenvertaling en de Statenvertaling zijn beschikbaar\n"
        "- **Taal**: Nederlands"
    )


def _render_vragen():
    st.header("Veelgestelde vragen")

    _qa = [
        (
            "Voor wie is VoorbereidVoorgaan.nl?",
            "Het platform is in de eerste plaats gemaakt voor PKN-predikanten. Iedere voorganger in Nederland "
            "die regelmatig een dienst voorbereidt, kan het gebruiken, dus ook voorgangers uit bijvoorbeeld de "
            "CGK of de NGK.",
        ),
        (
            "Is dit een ghostwriter?",
            "Nee. U krijgt exegetische aantekeningen, liedsuggesties, preekschetsen en andere analyses als "
            "materiaal voor uw voorbereiding. Wat er in de preek komt, hoe u het zegt en welke theologische "
            "keuzes u maakt, bepaalt u zelf.",
        ),
        (
            "Hoe betrouwbaar is de output?",
            "Taalmodellen maken fouten. Ze missen nuances, leggen soms verkeerde accenten en kunnen dingen "
            "verzinnen. We beperken dat met openbare bronnen met bronvermelding (CBS, verkiezingsuitslagen), "
            "Bijbelteksten uit een eigen database en een brede homiletische literatuurbasis. U kunt elke "
            "uitkomst aanpassen of verwijderen voordat een volgende analyse erop voortbouwt. Gebruik de "
            "uitkomsten als hulpmiddel naast uw eigen oordeel.",
        ),
        (
            "Welke gemeenten en locaties worden ondersteund?",
            "Heel Nederland. Voor elke plaats en wijk kan een analyse worden gemaakt, op basis van de cijfers "
            "die het CBS daarvoor publiceert.",
        ),
        (
            "Wat kost het?",
            "Tijdens de testperiode is het voor testgebruikers gratis. Daarna betaalt u de kostprijs: wat de "
            "ingezette taalmodellen kosten, zonder abonnement. Een volledige homiletische analyse kost enkele "
            "euro's. In de praktijk gebruiken de meeste voorgangers maar een deel van de onderdelen, naast hun "
            "gewone voorbereiding.",
        ),
        (
            "Hoe betaal ik?",
            "Betalen gaat via Mollie, met iDEAL en andere gangbare betaalmethoden. Na betaling heeft u "
            "tegoed in uw account om nieuwe analyses te starten.",
        ),
        (
            "Hoe meld ik me aan?",
            "Via de knop 'Registreren'. VoorbereidVoorgaan.nl is nog in een vroege testfase. Als tester helpt "
            "u het platform te verbeteren. Onderdelen kunnen in deze periode nog veranderen.",
        ),
        (
            "Is mijn data veilig?",
            "Ja. We slaan alleen op wat nodig is voor de analyses (locatie, gemeente, datum) en voor de "
            "betalingen. We verkopen uw gegevens niet en gebruiken ze niet commercieel. Feedback die u geeft, "
            "slaan we geanonimiseerd op. We houden ons aan de AVG.",
        ),
        (
            "Welke bijbelvertaling wordt gebruikt?",
            "Standaard de Nieuwe Bijbelvertaling (NBV21). U kunt ook kiezen voor de Bijbel in Gewone Taal "
            "(BGT), de Herziene Statenvertaling (HSV) of de Statenvertaling (SV). Het Grieks bij de NBV21 komt "
            "uit de Nestle-Aland (NA28), het Grieks bij de (H)SV uit de gereconstrueerde Textus Receptus. Voor "
            "lezingen uit het Oude Testament gebruiken we het Hebreeuws van de Biblia Hebraica Stuttgartensia. "
            "De Bijbelteksten staan in een eigen database.",
        ),
        (
            "Welk leesrooster?",
            "Het Oecumenisch Leesrooster, dat in de PKN het meest gebruikt wordt. U kunt ook eigen lezingen "
            "invoeren.",
        ),
        (
            "Kan ik zelf een preektraditie kiezen?",
            "Ja. U kunt een preekschets laten maken in de stijl van een bepaalde homileet, bijvoorbeeld Lowry, "
            "Buttrick, Brueggemann, Rutledge, Noordmans of Sölle.",
        ),
        (
            "Hoe wordt feedback gebruikt?",
            "Het cijfer en de toelichting die u per onderdeel geeft, verwerken we anoniem. We gebruiken ze om "
            "de analyses te verbeteren.",
        ),
        (
            "Wat is de relatie met de universiteit?",
            "Wim Otte is verbonden aan de Universiteit Utrecht en de Tilburg School of Catholic Theology. "
            "VoorbereidVoorgaan.nl is geen onderzoeksproject van die instellingen.",
        ),
    ]

    for vraag, antwoord in _qa:
        with st.expander(vraag):
            st.markdown(antwoord)


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Home", "Over ons", "Methode", "Werkwijze", "Vragen"])

with tab1:
    _render_home()
with tab2:
    _render_over_ons()
with tab3:
    _render_methode()
with tab4:
    _render_werkwijze()
with tab5:
    _render_vragen()

st.divider()
st.caption("Non-profit · © 2026 VoorbereidVoorgaan.nl · Jan-Jaap Gobius du Sart & Wim Otte")
