#include <Stepper.h>
#include <Servo.h>
Servo servo;

int down = 40, up = 0;
int step_delay = 150, step_delay_2 = 150;
 
#define STEP_PIN      7
#define DIR_PIN       5
#define EN_PIN        9
#define STEP_PIN_2    13
#define DIR_PIN_2     11
#define EN_PIN_2      15
#define butt          38
 
#define sv              A14
#define pot             A2
#define sensor_line     A0
 
#define scl     21
#define sda     20

const int stepsPerRevolution = 200; // Стандартное значение для 1.8° без редуктора
const int stepsPerCM = 100; // **Это ваше калибровочное значение, например, 100 шагов/см**

void setup() {
  // Настройка пинов как выходов
  pinMode(STEP_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  pinMode(EN_PIN, OUTPUT);
  pinMode(STEP_PIN_2, OUTPUT);
  pinMode(DIR_PIN_2, OUTPUT);
  pinMode(EN_PIN_2, OUTPUT);

  servo.attach(32);

  servo.write(down);
  delay(100);

  digitalWrite(EN_PIN, 0);  // Включить драйвер
  digitalWrite(DIR_PIN, 1); // Задать направление
  digitalWrite(EN_PIN_2, 0);  // Включить драйвер
  digitalWrite(DIR_PIN_2, 1); // Задать направление

  Serial.begin(9600);
  Serial.println("Старт");
}

void single_step(int st = step_delay) { //прокрутка на 1 шаг
  digitalWrite(STEP_PIN, HIGH);
  delayMicroseconds(st);
  digitalWrite(STEP_PIN, LOW);
  delayMicroseconds(st);
}
void single_step_2(int st = step_delay_2) { //прокрутка на 1 шаг
  digitalWrite(STEP_PIN_2, HIGH);
  delayMicroseconds(st);
  digitalWrite(STEP_PIN_2, LOW);
  delayMicroseconds(st);
}
void test_step() {
  single_step();
  single_step_2();
}
 
void test_servo(long t = 1000) {
  servo.write(down);
  delay(t);
  servo.write(up);
  delay(t);
}

void loop() {
  test _step();
}
