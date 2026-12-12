from datetime import datetime, date

def calculate_age(birthdate: str) -> int:
    """
    Calculates the age based on the provided birthdate.

    Args:
        birthdate (str): The birthdate in 'YYYY-MM-DD' format.

    Returns:
        int: The calculated age.
    """
    birthdate_obj = datetime.strptime(birthdate, "%Y-%m-%d")
    today = datetime.now()
    age = today.year - birthdate_obj.year - ((today.month, today.day) < (birthdate_obj.month, birthdate_obj.day))
    return age

def get_current_time() -> datetime:
    """
    Returns the current date and time as a datetime object.
    """
    return datetime.now()

def shred_simple_json(json_data: dict, process_date: datetime) -> dict:
    """
    Shreds a simple JSON object into a flat dictionary.

    Args:
        json_data (dict): The JSON object to shred.
        process_date (datetime): The date and time when the data was processed.

    Returns:
        dict: A flat dictionary with keys representing the nested structure.
    """
    data = {"process_date": process_date.isoformat()}
    if not isinstance(json_data, (dict, list)):  
        raise ValueError("Input must be a dictionary or a list.")

    if isinstance(json_data, dict):
        json_data = [json_data]

    for item in json_data:
        if not isinstance(item, dict):
            raise ValueError("All items in the list must be dictionaries.")

        for key, value in item.items():
            if isinstance(value, dict):
                for sub_key, sub_value in value.items():
                    data[f"{key}_{sub_key}"] = str(sub_value)
            else:
                data[key] = str(value)

    return data

def shred_nested_json(json_data: dict) -> dict:
    """
    Shreds a nested JSON object into a flat dictionary.

    Args:
        json_data (dict): The JSON object to shred.

    Returns:
        dict: A flat dictionary with keys representing the nested structure.
    """
    def _shred(data, parent_key='', sep='_'):
        items = []
        for k, v in data.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(_shred(v, new_key, sep=sep).items())
            else:
                items.append((new_key, v))
        return dict(items)

    return _shred(json_data)




test_json = """
{
    "serial": "13051",
    "sid": "45253",
    "uuid": "f8692bcc-38f2-4df1-8b90-70edee3668f7",
    "token": "AH43ObPYHAq5TvlUVQT6G_NfIrKY4mfmqOVipRJTO0o",
    "uri": "/publish-with-us",
    "created": "1783433179",
    "completed": "1783433302",
    "changed": "1783433302",
    "in_draft": "0",
    "current_page": "webform_confirmation",
    "remote_addr": "141.101.98.32",
    "uid": "0",
    "langcode": "en",
    "webform_id": "dc_test_authorship_lead_form",
    "entity_type": "paragraph",
    "entity_id": "32570",
    "locked": "0",
    "sticky": "0",
    "notes": "",
    "metatag": "meta",
    "data": {
        "country": {
            "address": "",
            "address_2": "",
            "city": "",
            "country": "Nigeria",
            "postal_code": "",
            "state_province": ""
        },
        "email": "oluwatobiojabello6@gmail.com",
        "form": "Authorship Lead Form",
        "form_uid": "ALF55",
        "is_organic": "1",
        "job_title": "Academic - Research",
        "name_1": {
            "degree": "",
            "first": "Oluwatobi",
            "last": "OJABELLO",
            "middle": "",
            "suffix": "",
            "title": "Dr"
        },
        "organisation_institution": "BusinessDay Media ltd.",
        "page_url": "/publish-with-us",
        "referrer": "utm_source=[current-page:query:utm_source],utm_campaign=[current-page:query:utm_campaign],utm_medium=[current-page:query:utm_medium]",
        "url": "https://www.emeraldgrouppublishing.com/publish-with-us",
        "url_2": "",
        "yes_i_m_happy_for_you_to_send_marketing_communications_to_the_pe": "1"
    }
}
"""

print(shred_simple_json(eval(test_json), get_current_time()))

print('---------------------------------------------------------')
print(shred_nested_json(eval(test_json)))


print('---------------------------------------------------------')

print(calculate_age("1990-05-15"))  # Example birthdate
print(calculate_age("1991-07-15"))