import json
import csv
import xml.etree.ElementTree as ET
import xml.dom.minidom as dom

class FileConverter:

    @staticmethod
    def convertToCSV(file_path):
        if file_path.endswith('.json'):
            with open(file_path) as f:
                data = json.load(f)
                csv_file_path = 'converted_' + file_path.split('/')[-1].replace('.json', '.csv')
                with open(csv_file_path, 'w') as csv_file:
                    writer = csv.writer(csv_file)

                    if data:
                        writer.writerow(data[0].keys())
                    for item in data:
                        writer.writerow(item.values())
                    # for item in data:
                    #     writer.writerow(item.values())
                return csv_file_path
            
        elif file_path.endswith('.xml'):
            tree = ET.parse(file_path)
            root = tree.getroot()
            records = list(root)
            header = [child.tag for child in records[0]]
            csv_file_path = 'converted_' + file_path.split('/')[-1].replace('.xml', '.csv')

            with open(csv_file_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(header)

                for rec in records:
                    row = [(rec.find(tag).text or '') if rec.find(tag) is not None else ''
                           for tag in header]
                    writer.writerow(row)

            return csv_file_path
        

    @staticmethod
    def convertToXML(file_path):

        def convert_data_to_xml(root, data):
            for item in data:
                child = ET.SubElement(root, 'item')
                for key, value in item.items():
                    subchild = ET.SubElement(child, key)
                    subchild.text = str(value)

        if file_path.endswith('.csv'):
            with open(file_path, 'r') as csv_file:
                reader = csv.DictReader(csv_file)
                root = ET.Element('data')
                convert_data_to_xml(root, reader)

        elif file_path.endswith('.json'):
            with open(file_path) as f:
                data = json.load(f)
                root = ET.Element('data')
                convert_data_to_xml(root, data)

        xml_str = ET.tostring(root, encoding='utf-8')
        xml_str = dom.parseString(xml_str)
        pretty_xml = xml_str.toprettyxml()

        xml_file_path = 'converted_' + file_path.split('/')[-1].replace(file_path.split('.')[-1], 'xml')

        with open(xml_file_path, 'w') as xml_file:
            xml_file.write(pretty_xml)

        return xml_file_path

    @staticmethod
    def convertToJSON(file_path):
        if file_path.endswith('.csv'):
            with open(file_path, 'r') as csv_file:
                reader = csv.reader(csv_file)
                data = []
                headers = next(reader)

                for row in reader:
                    item = {}
                    for i in range(len(headers)):
                        item[headers[i]] = row[i]
                    data.append(item)
            json_file_path = 'converted_' + file_path.split('/')[-1].replace('.csv', '.json')

            with open(json_file_path, 'w') as json_file:
                json.dump(data, json_file, indent=4)
            return json_file_path
        
        elif file_path.endswith('.xml'):
            tree = ET.parse(file_path)
            root = tree.getroot()
            data = []

            for child in root:
                item = {}
                for elem in child:
                    item[elem.tag] = elem.text
                data.append(item)
            json_file_path = 'converted_' + file_path.split('/')[-1].replace('.xml', '.json')

            with open(json_file_path, 'w') as json_file:
                json.dump(data, json_file, indent=4)
            return json_file_path