/*
  Das Skript basisert auf einem Skript von Rui Santos.
  Viele Teile sind leicht verändert/ umbenannt/ gelöscht.
  Teile die 100% von uns sind, sind markiert.
  Copyright siehe folgende.
  
  Rui Santos
  Complete project details at https://RandomNerdTutorials.com/esp32-web-bluetooth/
  
  Permission is hereby granted, free of charge, to any person obtaining a copy
  of this software and associated documentation files.
  
  The above copyright notice and this permission notice shall be included in all
  copies or substantial portions of the Software.
*/

// works with esp32 lib 2.0.14 NOT 3.0.0
// mac: 08:B6:1F:27:93:D8

#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLEUtils.h>
#include <BLE2902.h>

// >>> UNSER CODE ANFANG >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#include <ESP32Servo.h>

#define SERVO_N 3
static const int servosPins[SERVO_N] = {16, 17, 18};
Servo servos[SERVO_N];
int servo_values[SERVO_N];
static const int SERVO_VALUE_0[SERVO_N] = {0, 0, 0};
static const int SERVO_VALUE_1[SERVO_N] = {98, 98, 75};  // different servos have different ranges
// <<< UNSER CODE ENDE <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

BLEServer* pServer = NULL;
BLECharacteristic* pServoCharacteristic = NULL;
bool deviceConnected = false;
bool oldDeviceConnected = false;

// See the following for generating UUIDs:
// https://www.uuidgenerator.net/

#define SERVICE_UUID              "19b10000-e8f2-537e-4f6c-d104768a1214"
#define SERVO_CHARACTERISTIC_UUID "19b10002-e8f2-537e-4f6c-d104768a1214"

class MyServerCallbacks: public BLEServerCallbacks {
    void onConnect(BLEServer* pServer) {
      deviceConnected = true;
    };

    void onDisconnect(BLEServer* pServer) {
      deviceConnected = false;
    }
};

class MyCharacteristicCallbacks : public BLECharacteristicCallbacks {
    void onWrite(BLECharacteristic* pServoCharacteristic) {
        std::string value = pServoCharacteristic->getValue();
        if (value.length() > 0) {
            Serial.print("Characteristic event, written: ");
            
// >>> UNSER CODE ANFANG >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
            for (int i=0; i<SERVO_N; i++) {
              servo_values[i] = static_cast<int>(value[i]);
              Serial.print(servo_values[i]);
              Serial.print(" ");
              if (servo_values[i] == 1) {
                servos[i].write(SERVO_VALUE_1[i]);
              }
              else {
                servos[i].write(SERVO_VALUE_0[i]);
              }
            }
            Serial.println("");
// <<< UNSER CODE ENDE <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

        }
    }
};

void setup() {
  Serial.begin(115200);

// >>> UNSER CODE ANFANG >>>
  for (int i=0; i<SERVO_N; i++) {
    servos[i].attach(servosPins[i]);
    servos[i].write(SERVO_VALUE_0[i]);
  }
// <<< UNSER CODE ENDE <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

  // Create the BLE Device
  BLEDevice::init("ESP32");

  // Create the BLE Server
  pServer = BLEDevice::createServer();
  pServer->setCallbacks(new MyServerCallbacks());

  // Create the BLE Service
  BLEService *pService = pServer->createService(SERVICE_UUID);

  // Create the Servo button Characteristic
  pServoCharacteristic = pService->createCharacteristic(
                      SERVO_CHARACTERISTIC_UUID,
                      BLECharacteristic::PROPERTY_WRITE
                    );

  // Register the callback for the ON button characteristic
  pServoCharacteristic->setCallbacks(new MyCharacteristicCallbacks());

  // https://www.bluetooth.com/specifications/gatt/viewer?attributeXmlFile=org.bluetooth.descriptor.gatt.client_characteristic_configuration.xml
  // Create a BLE Descriptor
  pServoCharacteristic->addDescriptor(new BLE2902());

  // Start the service
  pService->start();

  // Start advertising
  BLEAdvertising *pAdvertising = BLEDevice::getAdvertising();
  pAdvertising->addServiceUUID(SERVICE_UUID);
  pAdvertising->setScanResponse(false);
  pAdvertising->setMinPreferred(0x0);  // set value to 0x00 to not advertise this parameter
  BLEDevice::startAdvertising();
  Serial.println("Waiting a client connection to notify...");

// >>> UNSER CODE ANFANG >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
  // move servos for testing
  for (int i=0; i<SERVO_N; i++) {
      servos[i].write(SERVO_VALUE_1[i]);
  }
  delay(1000);
  for (int i=0; i<SERVO_N; i++) {
      servos[i].write(SERVO_VALUE_0[i]);
  }
}
// <<< UNSER CODE ENDE <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

void loop() {
    // disconnecting
    if (!deviceConnected && oldDeviceConnected) {
        Serial.println("Device disconnected.");
        delay(500); // give the bluetooth stack the chance to get things ready
        pServer->startAdvertising(); // restart advertising
        Serial.println("Start advertising");
        oldDeviceConnected = deviceConnected;
    }
    // connecting
    if (deviceConnected && !oldDeviceConnected) {
        // do stuff here on connecting
        oldDeviceConnected = deviceConnected;
        Serial.println("Device Connected");
    }
}
