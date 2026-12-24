# Day 2 Glossary

- **Back pressure:** a limit on how many files can wait in a connection. When it is reached, NiFi pauses the processor that feeds the connection.
- **Canvas:** the NiFi work area where you place and connect processors.
- **Connection:** the arrow between two processors. Files wait there, in a queue, until the next processor is ready.
- **Flow definition:** a saved copy of your flow, as a JSON file, that you can load into another NiFi.
- **FlowFile:** one file moving through NiFi, along with details about it, such as its filename. NiFi calls those details attributes.
- **Lineage:** the path one file took, drawn as a diagram.
- **Process group:** a box on the canvas that holds a whole flow.
- **Processor:** a building block that does one job, such as reading a file or checking its values.
- **Provenance:** NiFi's record of what happened to each file and when.
- **Quarantine:** a separate folder for files that need a person to look at them.
- **Relationship:** a named result from a processor, such as `success` or `failure`. It decides which connection a file follows next.
