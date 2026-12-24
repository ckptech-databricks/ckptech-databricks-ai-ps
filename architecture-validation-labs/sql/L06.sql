-- Admin separately provisions synthetic table {{P}}_access; no grants changed by this file.
SELECT current_user() AS executing_identity;
DESCRIBE TABLE EXTENDED {{P}}_access;
SHOW GRANTS ON TABLE {{P}}_access;
-- Inspect inherited privileges, ownership and actual audit/lineage evidence separately.
