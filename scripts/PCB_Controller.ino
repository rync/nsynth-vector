#include <Encoder.h>

Encoder kn1(2, 3), kn2(4, 5), kn3(6, 7), kn4(8, 9), kn5(10, 11), kn6(12, 13);
long oldP[6] = {-1,-1,-1,-1,-1,-1};

void setup() {
  usbMIDI.begin();
}

void loop() {
  long newP[6] = {kn1.read()/4, kn2.read()/4, kn3.read()/4, kn4.read()/4, kn5.read()/4, kn6.read()/4};
  for (int i = 0; i < 6; i++) {
    if (newP[i] != oldP[i]) {
      // CC 20=Page, 21=Focus, 22-25=Parameters
      usbMIDI.sendControlChange(20 + i, constrain(newP[i], 0, 127), 1);
      oldP[i] = newP[i];
    }
  }
  while (usbMIDI.read()) {}
  delay(5);
}