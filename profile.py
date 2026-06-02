"""POWDER profile for UofSC Network Tools and Protocols labs.

Base topology for Lab 2:

    h1 -------- h2

h1: 10.0.0.1/8
h2: 10.0.0.2/8
"""

import geni.portal as portal
import geni.rspec.pg as pg


pc = portal.Context()
request = pc.makeRequestRSpec()

node_types = [
    ("d430", "Emulab, d430"),
    ("d710", "Emulab, d710"),
    ("d740", "Emulab, d740"),
]

pc.defineParameter(
    "hardware_type",
    "Hardware type",
    portal.ParameterType.STRING,
    defaultValue=node_types[0],
    legalValues=node_types,
    longDescription="POWDER node hardware type. Default is d430."
)

params = pc.bindParameters()

image = "urn:publicid:IDN+emulab.net+image+emulab-ops//UBUNTU22-64-STD"

# Host h1
h1 = request.RawPC("h1")
h1.hardware_type = params.hardware_type
h1.disk_image = image

h1_if = h1.addInterface("if0")
h1_if.addAddress(pg.IPv4Address("10.0.0.1", "255.0.0.0"))

h1.addService(
    pg.Execute(
        shell="sh",
        command="sudo bash /local/repository/setup.sh h1"
    )
)

# Host h2
h2 = request.RawPC("h2")
h2.hardware_type = params.hardware_type
h2.disk_image = image

h2_if = h2.addInterface("if0")
h2_if.addAddress(pg.IPv4Address("10.0.0.2", "255.0.0.0"))

h2.addService(
    pg.Execute(
        shell="sh",
        command="sudo bash /local/repository/setup.sh h2"
    )
)

# Direct link between h1 and h2
link = request.Link("h1-h2-link")
link.addInterface(h1_if)
link.addInterface(h2_if)

pc.printRequestRSpec(request)
