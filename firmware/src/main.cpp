#include <Arduino.h>

void setup() {
  Serial.begin(115200);
}

void loop() {
  Serial.println("PocketLab zinda hai");
  delay(1000);
}