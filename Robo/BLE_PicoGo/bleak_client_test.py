'''
DISCLAIMER:
    Structure of this client from the BLEAK documentation:
    https://pypi.org/project/bleak/0.11.0/ (last access: 03.06.24)
    - necessary changes to the names were made
    - own code is marked 
'''

import json
import asyncio
from bleak import BleakClient

# Defined UUID from the PicoGo
NOTIFY_CHARACTERISTIC_UUID = '6E400003-B5A3-F393-E0A9-E50E24DCCA9E'
WRITE_CHARACTERISTIC_UUID = '6E400002-B5A3-F393-E0A9-E50E24DCCA9E'

async def notification_handler(sender, data):
    #print(f"Notification from {sender}: {data.decode()}")
    try:
        received_data = json.loads(data.decode().strip())
        print(f"Response: {received_data['response']}")
    except json.JSONDecodeError:
        print("Received data is not valid JSON")
   
    
async def run(address, loop):
    async with BleakClient(address, loop=loop) as client:
        await client.start_notify(NOTIFY_CHARACTERISTIC_UUID, notification_handler)

        ### Start own code
        val = 'None'
        while val != '0':
            val = input("Command (forward: 1, left: 2, backward: 3, right: 4, stop: 0): ")
            while val not in ['0', '1', '2', '3', '4']:
                print("Invalid input. Try again:")
                val = input("Command (forward: 1, left: 2, backward: 3, right: 4, stop: 0): ")

            if val == '1':
                command = 'start'
            elif val == '2':
                command = 'left'
            elif val == '3':
                command = 'backward'
            elif val == '4':
                command = 'right'
            else:
                command = 'stop'
                #break
        ### End own code
        
            #await client.write_gatt_char(uuid, command.encode())
            await client.write_gatt_char(WRITE_CHARACTERISTIC_UUID, json.dumps({"command": command}).encode())
            await asyncio.sleep(1)
            #data = await client.read_gatt_char(uuid)
            #print('Erhalten: ', data.decode())
            
        await client.stop_notify(NOTIFY_CHARACTERISTIC_UUID)
            
#address = '01:C1:00:02:68:56'
#address = '01:C1:00:01:87:A4'
address = 'D8:3A:DD:96:6A:22' # own code
#uuid = 'FFE1'
#uuid = '6E400002-B5A3-F393-E0A9-E50E24DCCA9E'
#uuid = '6E400001-B5A3-F393-E0A9-E50E24DCCA9E'
loop = asyncio.get_event_loop()
loop.run_until_complete(run(address,loop))
        