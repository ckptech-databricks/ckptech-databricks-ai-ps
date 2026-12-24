-- Run separately in each authorized test identity; admin creates synthetic table beforehand.
SELECT current_user() AS executing_identity;
SELECT count(*) AS n FROM {{P}}_access;
-- For a denied role retain exact permission error, not generic failure.
-- Direct storage path tests are separate, authorized by security owner.
