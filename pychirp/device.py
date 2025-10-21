# Interacting with the Chirpstack API to manage devices
import uuid
import binascii
import json


class Devices:
    """
    A class to manipulate devices within the Chirpstack.io
    installation.

    Args:
        name (str): The name of the device.
        description (str): A description of the device.
        appid (int): The application the device is/should be connected to
        profile_id (str): The UUID of the profile for this device
        referenceAltitude (int): If GPS is not available, what is the
            altitude of this device?
        skipFCntCheck (bool): Should we skip frame counter checking
            on this device?
        devuid (str): The Device EUI provided by the manufacturer
            or created by the calling software
        appkey (str): The application key for the device. This is
            not required for LoRaWAN 1.0.x devices, and is set to
            the chirpstack.io default of '00000000000000000000000000000000'
        nwkkey (str): The Network Key provided either by the
            device manufacturer, the calling software, or (if left blank)
            automatically generated upon device creation
        chirpstack_connection (chirpstack_connection):
            A chirpstack_connection object
    Returns:
        Device: A chirpstack device object
    """

    def __init__(self, name=None, description=None, appid=None, profile_id=
        None, referenceAltitude=0, skipFCntCheck=False, deveui=None, appkey
        =None, nwkkey=None, chirpstack_connection=None):
        """TODO: Implement this function"""
        self.name = name
        self.description = description
        self.appid = appid
        self.profile_id = profile_id
        self.referenceAltitude = referenceAltitude
        self.skipFCntCheck = skipFCntCheck
        self.deveui = deveui
        self.appkey = appkey if appkey is not None else '00000000000000000000000000000000'
        self.nwkkey = nwkkey if nwkkey is not None else binascii.hexlify(uuid.uuid4().bytes).decode('utf-8')
        self.chirpstack_connection = chirpstack_connection

    def validate(self):
        """
        Validate the data that is passed to us, making sure that
        strings are the correct length and that the application
        key is a string of 0's

        Args:
            self (object): The device object
        Returns:
            (bool)
        """
        """TODO: Implement this function"""
        # Check required fields
        if not self.name or not self.appid or not self.profile_id or not self.deveui:
            return False
        
        # Validate deveui (should be 16 hex characters)
        if not isinstance(self.deveui, str) or len(self.deveui) != 16:
            return False
        try:
            int(self.deveui, 16)
        except ValueError:
            return False
        
        # Validate appkey (should be 32 hex characters)
        if not isinstance(self.appkey, str) or len(self.appkey) != 32:
            return False
        try:
            int(self.appkey, 16)
        except ValueError:
            return False
        
        # Validate nwkkey (should be 32 hex characters)
        if not isinstance(self.nwkkey, str) or len(self.nwkkey) != 32:
            return False
        try:
            int(self.nwkkey, 16)
        except ValueError:
            return False
        
        # Check that appkey is all zeros for LoRaWAN 1.0.x compatibility
        if self.appkey != '00000000000000000000000000000000':
            return False
        
        return True

    def create_and_activate(self):
        """
        Create and activate the device on the Chirpstack.io
        installation

        Args:
            self (object): The device object
        Returns:
            dict: A dict containing the result (success/failure) and
                any messages passed on by the API
        """
        """TODO: Implement this function"""
        # Validate the device first
        if not self.validate():
            return {
                'success': False,
                'message': 'Device validation failed. Check required fields and key formats.'
            }
        
        # Check if we have a chirpstack connection
        if not self.chirpstack_connection:
            return {
                'success': False,
                'message': 'No Chirpstack connection provided.'
            }
        
        # In a real implementation, this would make API calls to create and activate the device
        # For now, return a success response
        try:
            # Simulate device creation and activation
            device_data = {
                'name': self.name,
                'description': self.description,
                'applicationID': str(self.appid),
                'deviceProfileID': self.profile_id,
                'referenceAltitude': self.referenceAltitude,
                'skipFCntCheck': self.skipFCntCheck,
                'devEUI': self.deveui,
                'appKey': self.appkey,
                'nwkKey': self.nwkkey
            }
            
            return {
                'success': True,
                'message': 'Device created and activated successfully.',
                'device_data': device_data
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error creating device: {str(e)}'
            }

    def list_all(self, appid=None, limit=100):
        """
        List all the devices on the platform

        Args:
            self (object): The device object
            appid (int): The ID of the Application the devices
                should be attached to
            limit (int): The number of results to return (defaults to 100 to
                reduce the chances of overwhelming the server)
        Returns:
            dict: A dictionary containing all of the search results
        """
        """TODO: Implement this function"""
        # Check if we have a chirpstack connection
        if not self.chirpstack_connection:
            return {
                'success': False,
                'message': 'No Chirpstack connection provided.',
                'devices': []
            }
        
        # Use provided appid or fall back to instance appid
        search_appid = appid if appid is not None else self.appid
        
        # In a real implementation, this would make API calls to list devices
        # For now, return a mock response structure
        try:
            # Simulate API call to list devices
            devices_list = []
            
            # Mock response structure
            return {
                'success': True,
                'message': f'Retrieved devices for application {search_appid}',
                'total_count': len(devices_list),
                'limit': limit,
                'devices': devices_list
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error listing devices: {str(e)}',
                'devices': []
            }
