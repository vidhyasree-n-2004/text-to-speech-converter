int led = 13;
char command;

void setup() {
  pinMode(led, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available() > 0) {
    command = Serial.read();
    if (command == '1') {
      digitalWrite(led, HIGH);
    } else if (command == '0') {
      digitalWrite(led, LOW);
    }
  }
}