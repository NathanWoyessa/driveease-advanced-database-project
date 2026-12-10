--breaks the location table, replaces everything with the same data

UPDATE location
SET
    location_name = 'Test Location',
    city = 'Test City',
    province = 'Test Province',
    address = '123 Test Street';