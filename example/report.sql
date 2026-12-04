-- Audit the length and digits of shipment identifiers before check-digit verification.
SELECT shipment,LENGTH(sscc)=18 AND sscc NOT GLOB '*[^0-9]*' AS shape_valid
FROM observations
ORDER BY shipment;
