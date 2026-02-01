
// Pin LED
const int ledA = 2;  // cardboard
const int ledB = 3;  // glass
const int ledC = 4;  // metal
const int ledD = 5;  // paper
const int ledE = 6;  // plastic
const int ledF = 7;  // trash

char incomingChar;

void setup() {
  Serial.begin(9600);

  pinMode(ledA, OUTPUT);
  pinMode(ledB, OUTPUT);
  pinMode(ledC, OUTPUT);
  pinMode(ledD, OUTPUT);
  pinMode(ledE, OUTPUT);
  pinMode(ledF, OUTPUT);

  allLedOff();
  Serial.println("Arduino ready");
}

void loop() {
  if (Serial.available() > 0) {
    incomingChar = Serial.read();

    allLedOff();   

    switch (incomingChar) {
      case 'a': digitalWrite(ledA, HIGH); break;
      case 'b': digitalWrite(ledB, HIGH); break;
      case 'c': digitalWrite(ledC, HIGH); break;
      case 'd': digitalWrite(ledD, HIGH); break;
      case 'e': digitalWrite(ledE, HIGH); break;
      case 'f': digitalWrite(ledF, HIGH); break;
      case 'n': 
        break;
    }

    Serial.print("Received: ");
    Serial.println(incomingChar);
  }
}

void allLedOff() {
  digitalWrite(ledA, LOW);
  digitalWrite(ledB, LOW);
  digitalWrite(ledC, LOW);
  digitalWrite(ledD, LOW);
  digitalWrite(ledE, LOW);
  digitalWrite(ledF, LOW);
}
