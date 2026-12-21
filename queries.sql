-- Table: devices(device_id, device_type, status, assigned_to)

-- Q1: Which devices need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- Q2: How many devices of each type do we have?
SELECT device_type, COUNT(*) AS total
FROM devices
GROUP BY device_type
ORDER BY total DESC, device_type;

-- Q3: Which active or spare devices are available, and who has them?
SELECT device_id, device_type, status, assigned_to
FROM devices
WHERE status IN ('Active', 'Spare')
ORDER BY device_type, device_id;
