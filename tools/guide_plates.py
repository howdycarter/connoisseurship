"""Original diagrams illustrating the field guide's ten worked examples."""
from html import escape
from typing import NamedTuple


class Plate(NamedTuple):
    title: str
    description: str
    caption: str
    drawing: str


# The two proof lamps share a reflector and a rocker switch. Only the beam changes.
def lamp(x, warm=False):
    return f"""
    <g transform="translate({x} 0)">
      <path d="M-2 5V26M2 5V26"/>
      <path d="M-39 64L-88 134H88L39 64" fill="{'#ffda8d' if warm else '#fffdf7'}"
            stroke="#a5845d" stroke-dasharray="2 4" stroke-width="1"/>
      <circle cy="62" r="13" class="gold"/>
      <path d="M-10 38V24H10V38M-10 29H10M-10 33H10"/>
      <path d="M-48 62Q-12 45 -12 36H12Q12 45 48 62V66H-48Z" class="paper"/>
      <path d="M-48 62Q-12 45 -12 36H-1Q-3 48 -24 62Z" fill="url(#hatch)"/>
      <path d="M-48 62H48M6 37Q8 48 28 61M-17 44H17" stroke-width="1"/>
      <path d="M-21 139H21V169H-21Z" class="paper"/>
      <path d="M-13 143H13V164H-13Z" fill="url(#hatch)"/>
      <path d="M-13 143H13L11 159H-11Z" class="ink"/>
      <path d="M0 146V151" stroke="#fcf9f1"/>
      <text y="113" text-anchor="middle">{'Warm' if warm else 'Daylight'}</text>
    </g>"""


def crate(x, label, result):
    return f"""
    <g transform="translate({x} 0)">
      <path d="M-55 45L-36 26H55L38 45Z" fill="url(#hatch)"/>
      <path d="M38 45L55 26V94L38 113Z" fill="url(#hatch)"/>
      <path d="M-55 45H38V113H-55Z" class="gold"/>
      <path d="M-55 50H38M-55 58H38L55 39M-55 67H38M-55 81H38L55 62M-55 98H38M-55 104H38"
            stroke-width="1"/>
      <path d="M-51 45V113M-45 45V113M26 45V113M33 45V113" stroke-width="1.4"/>
      <path d="M-39 59H20V98H-39Z" class="paper"/>
      <text x="-10" y="87" text-anchor="middle" class="numbers">{label}</text>
      <text x="-6" y="153" text-anchor="middle">{result}</text>
    </g>"""


PLATES = {
    "writing": Plate(
        "The comparison",
        "Bars on the same scale show the invoice run taking 41 minutes in February and nine in March.",
        "The invoice run saved 32 minutes. Keep the delay in the same paragraph. "
        "Refunds still post a day late.",
        """
        <path d="M95 20V157M95 29H382" stroke-width="1"/>
        <path d="M95 34V23M165 34V23M235 34V23M305 34V23M375 34V23"
              stroke-width="1.5"/>
        <path d="M95 29H382" stroke-dasharray="1 6" stroke-width="7"/>
        <path d="M95 50H382V84H95Z" fill="url(#hatch)"/>
        <path d="M95 110H158V144H95Z" class="gold"/>
        <path d="M158 99V155M382 41V155" class="guide"/>
        <path d="M165 127H375M173 122L165 127L173 132M367 122L375 127L367 132"
              class="annotation"/>
        <text x="18" y="76">Feb</text><text x="18" y="136">Mar</text>
        <text x="394" y="76">41 min</text><text x="394" y="136">9 min</text>
        """,
    ),
    "content": Plate(
        "The wheel clinic",
        "A detached bicycle wheel beside a truing stand with two adjustable arms.",
        "Ask riders to take the wheel off before they arrive. The booking reserves a truing stand.",
        """
        <g transform="translate(118 76)">
          <circle r="66" class="ink"/><circle r="62" fill="none" stroke="#fcf9f1"
            stroke-width="2" stroke-dasharray="1 3"/>
          <circle r="58" class="paper"/><circle r="54"/>
          <g stroke-width="1">"""
        + "".join(f'<path transform="rotate({d})" d="M-8 0L0 -54M8 0L0 -54"/>'
                  for d in range(0, 360, 24))
        + """
          </g>
          <circle r="10" class="gold"/><circle r="4" class="ink"/>
          <path d="M-10 -66H-4V-44H-10Z" class="gold"/>
        </g>
        <path d="M314 23L326 23L338 40V108L315 128H295L314 112ZM394 23H406V112L425 128H405L382 108V40Z"
              fill="url(#hatch)"/>
        <path d="M314 23V112L295 128H425L406 112V23L395 32V114L411 128H309L325 114V32Z"
              class="paper"/>
        <path d="M319 38V102M401 38V102M330 42V103M390 42V103M314 108H338M382 108H406"/>
        <path d="M287 128H433V139H287Z" fill="url(#hatch)"/>
        <path d="M292 83H353V89H292ZM367 83H428V89H367Z" class="gold"/>
        <path d="M289 78H299V94H289ZM421 78H431V94H421Z" class="ink"/>
        <path d="M360 15V119M314 23H406" class="guide"/>
        <path d="M205 78H267M258 71L267 78L258 85" class="annotation"/>
        <g text-anchor="middle"><text x="118" y="171">Bring</text><text x="360" y="171">Reserve</text></g>
        """,
    ),
    "brand": Plate(
        "The visible mend",
        "An indigo knee patch under a magnifying glass shows the rows of white thread.",
        "Show the stitches before anyone mails a pair of jeans. An invisible mend is a different job.",
        """
        <g transform="rotate(-5 140 85)">
          <path d="M68 5L74 175M222 5L216 175M75 6L81 174M215 6L209 174"/>
          <path d="M77 14L82 167M213 14L208 167" stroke-dasharray="4 4" class="annotation"/>
          <path d="M90 43L198 40L201 138L92 136Z" fill="#25344f"/>
          <path d="M90 43L198 40L201 138L92 136Z" fill="url(#hatch)"/>
          <path d="M97 49H194V130H97Z M89 61H201M89 72H201M89 83H201M89 94H201M89 105H201M89 116H201"
                stroke="#fcf9f1" stroke-width="2" stroke-dasharray="6 4"/>
        </g>
        <path d="M149 78L283 27M149 110L285 142" class="guide"/>
        <circle cx="145" cy="94" r="16" stroke="#ffca70" stroke-width="3"/>
        <path d="M374 126L389 111L455 152Q463 172 439 172Z" class="ink"/>
        <path d="M392 118L448 156" stroke="#fff1cf"/>
        <circle cx="328" cy="83" r="73" class="gold"/>
        <circle cx="328" cy="83" r="67" fill="#25344f"/>
        <circle cx="328" cy="83" r="67" fill="url(#hatch)"/>
        <path d="M300 43H362M281 70H377M281 97H377M300 124H362" stroke="#fcf9f1"
              stroke-width="7" stroke-dasharray="24 13" stroke-linecap="round"/>
        """,
    ),
    "games": Plate(
        "One bell left",
        "The ship’s bell hangs between the departing ferry and a hammer on the broken pier.",
        "Give the player a deadline they can hear. At the second bell, anyone still on the pier "
        "spends the night mending it.",
        """
        <path d="M15 132H465M42 143H168M195 143H305M76 154H117M137 154H187M252 154H380M395 149H458"
              stroke-width="1"/>
        <path d="M26 100H160L139 132H46Z" fill="url(#hatch)"/>
        <path d="M30 107H155L148 118H37Z" class="ink"/>
        <path d="M47 100V72H137V100M41 72H142M82 72V49H124V72M78 49H129M100 49V22L127 29L100 34"
              class="paper"/>
        <path d="M55 80H129M90 57H115" stroke-width="8" stroke-dasharray="10 6"/>
        <path d="M35 118H148M105 72V100M95 72V100M52 92H86M113 92H131"/>
        <path d="M175 78H150M156 72L150 78L156 84M305 78H330M324 72L330 78L324 84"
              class="annotation"/>
        <g transform="translate(240 71) rotate(12)">
          <circle cy="-44" r="8"/><circle cy="36" r="10" class="ink"/>
          <path d="M-43 30Q-25 22 -25 -9C-25 -49 25 -49 25 -9Q25 22 43 30V36H-43Z" class="gold"/>
          <path d="M-44 30H44M-33 24H33M-26 12H26M-25 -12H25M-21 -24H21"/>
          <path d="M-29 25Q-23 11 -23 -6Q-22 -32 -4 -35Q-16 -20 -12 25Z" fill="url(#hatch)"/>
          <path d="M-35 -21Q-44 -12 -40 1M-42 -26Q-56 -15 -50 5M35 -21Q44 -12 40 1M42 -26Q56 -15 50 5"/>
        </g>
        <path d="M351 109H394L389 114L399 120H351ZM413 109H467V120H410L417 116Z" class="gold"/>
        <path d="M363 120H376V151H363ZM437 120H450V152H437Z" fill="url(#hatch)"/>
        <g transform="translate(403 43) rotate(33)">
          <path d="M-5 5H5L7 66Q0 72 -7 66Z" class="gold"/>
          <path d="M-31 7V-10H8Q26 -7 32 10Q18 1 7 7H-18V4H-24V7Z" class="ink"/>
          <path d="M-24 -6H9" stroke="#fff1cf" stroke-width="1"/>
        </g>
        """,
    ),
    "design": Plate(
        "The decimal point",
        "The decimal moves when each time is centered. Right alignment and equal-width digits "
        "give it a fixed column.",
        "Cover the digits. You should still be able to trace a straight line through the decimal points.",
        """
        <g text-anchor="middle">
          <text x="114" y="30">Centered</text><text x="362" y="30">Tabular, right</text>
          <path d="M28 44H200M280 44H452M28 49H200M280 49H452" stroke-width="1"/>
          <path d="M104 58H115V98H120V169H109V98H104Z" fill="#f6c16f" stroke="none"/>
          <text x="114" y="87">9.83</text><text x="114" y="126">11.11</text>
          <text x="114" y="165">88.88</text>
        </g>
        <path d="M400 58H414V169H400Z" fill="#f6c16f" stroke="none"/>
        <path d="M448 58V169" class="annotation"/>
        <g text-anchor="end">
          <text class="numbers" x="444" y="87">9.83</text>
          <text class="numbers" x="444" y="126">11.11</text>
          <text class="numbers" x="444" y="165">88.88</text>
        </g>
        <path d="M222 108H258M250 102L258 108L250 114" class="annotation"/>
        """,
    ),
    "ui": Plate(
        "Keep Elm Street",
        "Elm Street stays selected while the delivery filter changes from Delayed to All.",
        "Name the filter that hid the deliveries. Give dispatchers a way to clear it without "
        "typing the street again.",
        """
        <path d="M54 24H426V78H54L39 51Z" class="paper"/>
        <circle cx="60" cy="51" r="6" fill="url(#hatch)"/>
        <path d="M60 51H11M282 24V78" class="guide"/>
        <path d="M282 24H426V78H282Z" class="gold"/>
        <text x="93" y="59">Elm Street</text><text x="295" y="59">Delayed</text>
        <path d="M394 43L410 59M410 43L394 59"/>
        <path d="M54 110H426V164H54L39 137Z" class="paper"/>
        <circle cx="60" cy="137" r="6" fill="url(#hatch)"/>
        <path d="M60 137H11M282 110V164" class="guide"/>
        <text x="93" y="145">Elm Street</text><text x="295" y="145">All</text>
        <path d="M353 82V104M347 97L353 104L359 97" class="annotation"/>
        """,
    ),
    "ux": Plate(
        "The print queue",
        "Check the print queue first. A listed job needs its position. Only an absent job "
        "after a refresh gets a second print request.",
        "A dropped connection leaves the print job in doubt. While the queue is offline, "
        "save the job and offer another check.",
        """
        <path d="M36 32H132V71H36Z" fill="url(#hatch)"/>
        <path d="M43 15H113L126 28V63H43ZM113 15V28H126M54 34H113M54 44H107" class="paper"/>
        <path d="M20 59H147L155 68V111H12V68Z" class="gold"/>
        <path d="M13 70H154M27 85H140M18 111H149" stroke-width="3"/>
        <path d="M40 85H127L135 123H32Z" class="paper"/>
        <path d="M47 98H118M46 105H111M45 112H92" stroke-width="1.5"/>
        <text x="8" y="158">Check queue</text>
        <path d="M155 88H183V43H211M183 88V135H211M203 37L211 43L203 49M203 129L211 135L203 141"
              class="annotation"/>
        <circle cx="183" cy="88" r="5" class="gold"/>
        <text x="225" y="33">Listed</text><text x="225" y="65">Show position</text>
        <path d="M225 86H464" class="guide"/>
        <text x="225" y="124">Absent after refresh</text><text x="225" y="156">Offer to print again</text>
        """,
    ),
    "code": Plate(
        "Three crate counts",
        "A blank label means unknown, zero means empty, and 4O with a capital letter O is invalid.",
        "The last crate reads 4O with a letter O. If it becomes a blank, the caller loses the chance "
        "to report the error.",
        crate(86, "", "Unknown") + crate(246, "0", "Empty") + crate(406, "4O", "Invalid"),
    ),
    "labs": Plate(
        "The museum label",
        "A shortened wall label keeps the sample vase’s full accession number, including its leading zeros.",
        "Check the number after shortening the caption. A request to translate the same label "
        "should leave this skill idle.",
        """
        <path d="M18 166H176M43 171H165" stroke-width="1"/>
        <g transform="translate(97 0)">
          <path d="M-22 30C-69 4 -60 68 -40 73M22 30C69 4 60 68 40 73" stroke-width="6"/>
          <path d="M-22 30C-69 4 -60 68 -40 73M22 30C69 4 60 68 40 73" stroke="#fcf9f1"/>
          <path d="M-31 12H31V20Q10 27 28 44C77 75 33 133 12 148L27 157V166H-27V157L-12 148
                   C-33 133 -77 75 -28 44Q-10 27 -31 20Z" class="gold"/>
          <path d="M-31 20H31M-22 36H22M-27 44H27M-42 57H42M-47 69H47M-42 110H42
                   M-37 120H37M-12 148H12M-27 157H27"/>
          <path d="M-47 75H47M-44 103H44M-39 63H39" stroke-width="5" stroke-dasharray="4 3"/>
          <path d="M-48 83H48V95H-48Z" class="ink"/>
          <path d="M-27 44C-77 75 -33 133 -12 148Q-59 71 -9 44Z" fill="url(#hatch)"/>
        </g>
        <path d="M195 29H294V152H195ZM364 46H463V136H364Z" class="paper"/>
        <path d="M205 46H277M205 54H280M205 62H273M205 70H284M205 78H262M205 86H277M205 94H253
                 M374 63H450M374 71H446M374 79H431"/>
        <path d="M204 109H285V141H204ZM373 93H454V125H373Z" class="gold" stroke="none"/>
        <text class="numbers" x="215" y="134">0047</text>
        <text class="numbers" x="384" y="118">0047</text>
        <path d="M306 90H352M344 84L352 90L344 96" class="annotation"/>
        """,
    ),
    "foundations": Plate(
        "Spatial mapping",
        "The daylight lamp and its switch are on the left. The warm lamp and its switch are on the right.",
        "Sit at the proof table and point to the daylight switch. Can you find it before "
        "you read the label?",
        '<path d="M17 134H463M17 138H463"/>' + lamp(126) + lamp(354, warm=True),
    ),
}


def render_plate(key, example_id):
    plate = PLATES[key]
    number = list(PLATES).index(key) + 1
    drawing = plate.drawing
    if "url(#hatch)" in drawing:
        hatch = f"hatch-{key}"
        drawing = f"""<defs>
      <pattern id="{hatch}" width="5" height="5" patternUnits="userSpaceOnUse">
        <path d="M-1 1L1 -1M0 5L5 0M4 6L6 4" stroke="#251c12" stroke-width="1.2"/>
      </pattern>
    </defs>""" + drawing.replace("url(#hatch)", f"url(#{hatch})")
    return f"""<figure class="chapter-plate">
  <div><span>Plate {number:02}</span>{escape(plate.title)}</div>
  <svg viewBox="0 0 480 180" role="img" aria-label="{escape(plate.description)}"
       xmlns="http://www.w3.org/2000/svg">
    {drawing.strip()}
  </svg>
  <figcaption>{escape(plate.caption)}
    <a href="#example-{escape(example_id)}" aria-label="See example for {escape(plate.title)}">See example</a>
  </figcaption>
</figure>"""
