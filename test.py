import meshtastic
import meshtastic.serial_interface
from meshtastic.protobuf import portnums_pb2
from pubsub import pub


def onConnection(interface, topic=pub.AUTO_TOPIC):
    interface.sendText(
        "python test",
        destinationId="!02ee3374",
        wantAck=True,
        channelIndex=1,
        portNum=portnums_pb2.PortNum.TEXT_MESSAGE_APP,
    )


def onReceive(packet, interface):
    print(packet)


pub.subscribe(onConnection, "meshtastic.connection.established")
pub.subscribe(onReceive, "meshtastic.receive")

interface = meshtastic.serial_interface.SerialInterface()

try:
    while True:
        pass
except KeyboardInterrupt:
    interface.close()
