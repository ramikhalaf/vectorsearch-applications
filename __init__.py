from src.database.properties_template import properties

collection_name = 'Huberman_minilm_256'
description='Huberman Labs: 193 full-length transcripts'

client.create_collection(collection_name=collection_name,
                         properties=properties, 
                         description=description)