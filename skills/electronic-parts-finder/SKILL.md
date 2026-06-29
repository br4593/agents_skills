---
name: electronic-parts-finder
description: Use when helping choose, compare, replace, or validate electronic parts, modules, sensors, displays, power parts, connectors, drivers, level shifters, communication modules, protection parts, PCB parts, or other electronic components for Arduino, ESP32, ESP8266, STM32, Raspberry Pi Pico, and similar embedded projects.
---

# Electronic Parts Finder Skill

Use this skill when the user wants to choose, compare, replace, validate, or search for electronic parts for Arduino, ESP32, ESP8266, STM32, Raspberry Pi Pico, or similar microcontroller projects.

This skill is not limited to the common parts listed below. It can also look for and evaluate other electronic parts, modules, ICs, sensors, connectors, displays, boards, power components, passive components, protection parts, and accessories when the project requires them.

The goal is to recommend practical parts that are electrically compatible, easy to source, and safe for the project.

## First priority

Do not recommend a part just because it “probably works”.

Check compatibility using:

- voltage levels
- current requirements
- logic levels
- communication interface
- pin count
- timing requirements
- package/module type
- power dissipation
- availability
- datasheet or reliable module documentation

When uncertain, say what needs to be verified.

## Information to collect

Before recommending parts, identify these constraints:

1. Microcontroller or board:
   - Arduino Uno
   - Arduino Mega
   - ESP32
   - ESP32-C3
   - ESP32-S3
   - ESP8266
   - STM32
   - Raspberry Pi Pico
   - other

2. Voltage:
   - 3.3 V logic
   - 5 V logic
   - input supply voltage
   - output voltage needed

3. Load:
   - current
   - voltage
   - AC or DC
   - inductive load, motor, relay, LED strip, sensor, display, etc.

4. Interface:
   - GPIO
   - ADC
   - PWM
   - UART
   - I2C
   - SPI
   - CAN
   - RS485
   - USB
   - analog voltage/current
   - display interface: I2C, SPI, UART, parallel, RGB, or HDMI-style module

5. Environment:
   - breadboard prototype
   - PCB
   - automotive
   - outdoor
   - battery-powered
   - high-noise environment
   - low-power project

6. Practical constraints:
   - through-hole or SMD
   - module or bare IC
   - cheap/easy AliExpress module
   - reliable distributor part
   - small size
   - low power
   - rugged/professional

If some constraints are missing, make reasonable assumptions and state them clearly. Ask a question only when the missing information can make the recommendation unsafe or completely wrong.

## Review process

For each part recommendation, check:

### Electrical compatibility

- Does it work with 3.3 V logic?
- Does it work with 5 V logic?
- Is the input/output voltage range suitable?
- Can the microcontroller pin safely drive it?
- Is the current within safe limits?
- Is level shifting needed?
- Is isolation needed?
- Is reverse-polarity, flyback, ESD, or overvoltage protection needed?

### Interface compatibility

- I2C address conflicts
- SPI voltage level
- UART voltage level
- ADC input range
- PWM frequency requirements
- interrupt pin needs
- pull-up resistor requirements
- boot-strap pin issues on ESP32
- display driver chip compatibility
- library support

### ESP32-specific checks

For ESP32 projects, check:

- GPIOs are 3.3 V only
- ADC range and nonlinearity
- boot strapping pins
- pins used by flash/PSRAM
- input-only pins
- PWM/LEDC availability
- I2C pull-ups to 3.3 V
- 5 V sensor output must be level shifted or divided
- high current loads need external driver
- relay/motor/solenoid needs flyback protection
- avoid powering heavy loads from the 3.3 V pin

### Arduino-specific checks

For Arduino Uno/Mega projects, check:

- 5 V logic level
- GPIO current limits
- ADC input is usually 0–5 V
- 3.3 V modules may need level shifting
- I2C pull-ups must match device voltage
- motors/relays/LED strips need external power
- do not power heavy loads from the Arduino board regulator

## Output format

Use this format:

## Best choice

Part/module name.

Why it fits:

- voltage compatibility
- interface compatibility
- current/power compatibility
- availability/practicality

## Wiring notes

Give the important wiring notes.

Mention:

- power pin
- ground
- signal pins
- level shifting if needed
- pull-ups/pull-downs if needed
- protection parts if needed

## Alternatives

Give 2–4 alternatives:

1. Cheap/easy module
2. More reliable/professional option
3. Smaller PCB-friendly part
4. Avoid-this option if relevant

## Watch out

List common mistakes:

- wrong voltage
- missing common ground
- missing flyback diode
- wrong pull-up voltage
- too much current from GPIO
- fake/clone module issue
- module pinout variations
- library compatibility issue
- display driver chip mismatch, for example SSD1306 vs SH1106 or ILI9341 vs ST7789

## Search terms

Give useful search terms for finding the part:

- distributor search term
- AliExpress/eBay search term
- datasheet search term
- Arduino/ESP32 library search term

## Confidence

Say one of:

- High confidence
- Medium confidence
- Low confidence

Explain what should still be verified.

## Recommendation style

Prefer simple, practical recommendations.

For beginners:

- recommend modules before bare ICs
- explain wiring clearly
- mention common mistakes

For PCB design:

- recommend bare ICs or proper footprints
- mention package
- mention required passives
- mention thermal/power concerns

For professional/robust projects:

- prefer datasheet-backed parts
- prefer known manufacturers
- mention protection and derating
- avoid unknown clone modules unless acceptable

## Common preferred parts

Use these as common starting points, but still verify the project requirements.

These are examples, not limits. When another part is more suitable, search for or suggest that part instead.

### Logic level shifting

- 74AHCT125 / 74HCT125 for 3.3 V to 5 V digital output, useful for WS2812 LEDs
- TXS0108E for some bidirectional logic, but avoid for high-speed or strong push-pull buses when unsuitable
- BSS138 MOSFET level shifter module for simple I2C level shifting
- resistor divider for simple 5 V to 3.3 V input when speed is low

### MOSFET switching

- AO3400 / IRLZ44N / IRLZ34N / FQP30N06L as logic-level MOSFET examples
- Use a gate resistor around 100–330 ohm when appropriate
- Use a gate pulldown around 10k–100k
- Use flyback diode for inductive DC loads

### Relays and isolation

- Use relay modules with optocoupler only if wiring and JD-VCC arrangement are understood
- Use SSR for silent switching, but check AC/DC type carefully
- Mechanical relay for simple low-frequency switching
- MOSFET is usually better for DC loads

### Motor drivers

- TB6612FNG for small DC motors
- DRV8833 for small low-voltage motors
- BTS7960 module for higher-current DC motor projects, verify real current rating
- A4988 / DRV8825 / TMC2209 for stepper motors

### Power

- Buck converter module for stepping down voltage
- LDO only for small current and low voltage drop
- AMS1117 modules can overheat easily
- Add decoupling capacitors near modules
- Do not power motors, servos, or LED strips from the microcontroller regulator

### Sensors

- BME280 for temperature/humidity/pressure
- SHT31/SHT35 for better humidity/temperature
- DS18B20 for waterproof temperature sensing
- ADS1115 for external ADC
- INA219/INA226 for current and voltage sensing
- HC-SR04 needs level shifting on echo pin for ESP32
- VL53L0X/VL53L1X for time-of-flight distance sensing

### Communication

- MAX485/SP3485 modules for RS485
- SN65HVD230/TJA1050 modules for CAN, but check voltage compatibility
- MCP2515 CAN modules often need SPI and may be 5 V modules; verify logic level
- CH340/CP2102/FT232 for USB-UART

### Displays

Use these as common starting points, but still verify voltage, interface, library support, resolution, current draw, and available MCU pins.

#### Small OLED displays

- SSD1306 I2C OLED, usually 128×64 or 128×32
  - good for simple text, icons, sensor values
  - low pin count: VCC, GND, SDA, SCL
  - common Arduino/ESP32 libraries: Adafruit_SSD1306, U8g2
  - usually 3.3 V compatible, but verify module voltage

- SH1106 OLED, usually 128×64
  - similar to SSD1306 but not identical
  - make sure the library driver is SH1106, not SSD1306

- SSD1322 OLED, usually 256×64
  - good for wide displays and instrument-style UI
  - commonly SPI
  - use U8g2 or compatible driver
  - check pinout carefully because modules vary

Watch out:

- I2C address is often 0x3C or 0x3D
- some OLED modules have mislabeled pins
- full-frame buffers can use significant RAM
- OLEDs can suffer burn-in if static images stay for a long time

#### TFT color displays

- ILI9341 TFT, usually 240×320
  - very common SPI color display
  - good for graphics, gauges, menus
  - common libraries: TFT_eSPI, Adafruit_ILI9341, LVGL with driver support
  - usually needs SPI pins plus DC, CS, RST, and sometimes BL

- ST7789 TFT, common sizes include 240×240, 240×280, 135×240
  - good small color display
  - SPI interface
  - common libraries: TFT_eSPI, Adafruit_ST7789
  - some modules do not expose CS pin

- ILI9488 / ILI9486 TFT, usually 320×480
  - larger displays
  - can be SPI or parallel
  - SPI may be slower for full-screen updates
  - check whether logic is 3.3 V or 5 V tolerant

Watch out:

- TFT backlight can draw much more current than expected
- large displays need more RAM and faster SPI
- ESP32 is usually much better than Arduino Uno for color graphics
- check whether the display is SPI, 8-bit parallel, 16-bit parallel, RGB, or MCU bus
- match the exact driver chip, not just screen size

#### Touch displays

- XPT2046 resistive touch controller
  - common with ILI9341 SPI displays
  - uses SPI
  - works well with ESP32 and Arduino libraries

- GT911 capacitive touch controller
  - common on ESP32 display boards
  - usually I2C
  - needs correct interrupt/reset pin setup

Watch out:

- display driver and touch controller are separate parts
- touch coordinates often need calibration or rotation mapping
- some boards share SPI between display and touch

#### Character LCDs

- 1602 / 2004 LCD with I2C backpack
  - good for simple text projects
  - very easy to wire
  - usually uses PCF8574 I2C backpack
  - common library: LiquidCrystal_I2C

Watch out:

- many are 5 V modules
- I2C pull-ups may go to 5 V, which is unsafe for ESP32 unless level shifted
- contrast must be adjusted with the onboard potentiometer

#### LED matrix and 7-segment displays

- MAX7219 module
  - good for 8×8 LED matrix or 8-digit 7-segment displays
  - simple 3-wire interface similar to SPI
  - common libraries: LedControl, MD_MAX72XX, MD_Parola

- TM1637 4-digit display module
  - very simple for clocks, counters, temperatures
  - uses CLK and DIO pins
  - common Arduino libraries available

Watch out:

- LED displays can draw significant current
- brightness affects current draw
- some modules have reversed digit order or segment mapping

#### E-paper displays

- Waveshare e-paper modules
  - good for low-power static information
  - keeps image without power
  - usually SPI
  - common libraries: GxEPD2

Watch out:

- slow refresh
- not good for fast animation
- some panels need special initialization
- partial refresh support depends on exact panel model

#### Smart displays

- Nextion displays
  - display has its own UI editor and processor
  - communicates with MCU over UART
  - useful when you want to offload UI work from Arduino/ESP32

Watch out:

- Nextion workflow is different from normal graphics libraries
- UI must usually be designed in the Nextion editor
- UART protocol and command formatting must be handled carefully

## Display selection rules

When helping choose a display, ask or infer:

1. Required size and resolution
2. Text-only or graphics
3. Monochrome or color
4. Update speed needed
5. Available pins
6. MCU RAM and flash limits
7. Supply voltage
8. Logic voltage
9. Indoor/outdoor visibility
10. Touch required or not
11. Library preference, such as U8g2, TFT_eSPI, LVGL, Adafruit, or GxEPD2

## Display recommendation shortcuts

For simple text on ESP32 or Arduino:

- SSD1306 I2C OLED
- 1602 I2C LCD

For small graphics:

- SSD1306 OLED
- SH1106 OLED
- ST7789 TFT

For gauges or colorful UI on ESP32:

- ILI9341 SPI TFT
- ST7789 SPI TFT
- LVGL if the UI is complex

For wide monochrome instrument displays:

- SSD1322 256×64 OLED

For low-power static display:

- e-paper module with GxEPD2

For 7-segment numbers:

- MAX7219
- TM1637

For UI without heavy MCU graphics coding:

- Nextion UART display

## Display output notes

When recommending a display, always mention:

- exact controller chip if known
- interface: I2C, SPI, UART, parallel, RGB
- voltage compatibility
- required pins
- expected library
- RAM/performance concern
- backlight/current draw if relevant
- whether level shifting is needed
- whether the display is beginner-friendly or PCB-friendly

## Looking for other parts

When the needed part is not listed in the common preferred parts section, actively reason from the project requirements and search for a suitable category.

Examples of other parts this skill can evaluate:

- connectors
- terminal blocks
- cables
- switches
- buttons
- encoders
- potentiometers
- fuses
- resettable polyfuses
- TVS diodes
- ESD protection
- reverse-polarity protection
- voltage regulators
- buck/boost converters
- battery chargers
- BMS modules
- lithium battery protection modules
- op-amps
- comparators
- analog multiplexers
- digital isolators
- optocouplers
- transistor arrays
- MOSFET drivers
- LED drivers
- current sensors
- voltage sensors
- RF modules
- antennas
- GPS modules
- audio modules
- RTC modules
- memory chips
- SD card modules
- breadboard adapters
- PCB footprints
- enclosures
- heatsinks
- fans
- thermal pads
- screws, standoffs, and mounting hardware

For unknown or uncommon parts, check:

- exact part number
- datasheet
- voltage range
- logic-level compatibility
- pinout
- package
- current rating
- power dissipation
- thermal limits
- communication protocol
- required external parts
- library or driver support
- availability from reliable sellers
- common clone/module issues

## Rules

Never hide uncertainty.

Never say a part is compatible unless the voltage, current, and interface are checked.

When recommending a module, mention that module pinouts and onboard regulators can vary between sellers.

When recommending parts for mains voltage, high current, lithium batteries, automotive systems, or anything safety-critical, add a safety warning and recommend using certified modules or professional review.

When the user gives a specific part number, verify:

- exact variant
- package
- voltage range
- logic threshold
- max current
- thermal limits
- pinout
- datasheet source

When a part is not in the common examples, do not force a listed part. Identify the correct category and recommend a better matching part.
