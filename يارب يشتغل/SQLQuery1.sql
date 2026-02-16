use Cancer_ELT_DB

IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = 'stg')
    EXEC('CREATE SCHEMA stg');
GO

IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = 'clean')
    EXEC('CREATE SCHEMA clean');
GO

SELECT COUNT(*) AS SourceRows
FROM stg.cancer_diagnosis_data;

SELECT TOP 5 *
FROM stg.cancer_diagnosis_data;
GO

IF OBJECT_ID('clean.cancer_diagnosis_data', 'U') IS NOT NULL
BEGIN
    DROP TABLE clean.cancer_diagnosis_data;
END
GO

SELECT
    ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS AnonID,
    *
INTO clean.cancer_diagnosis_data
FROM stg.cancer_diagnosis_data;
GO


ALTER TABLE clean.cancer_diagnosis_data
ALTER COLUMN AnonID INT NOT NULL;
GO


ALTER TABLE clean.cancer_diagnosis_data
ADD CONSTRAINT PK_clean_cancer_diagnosis_data
PRIMARY KEY (AnonID);
GO


SELECT COUNT(*) AS CleanRows
FROM clean.cancer_diagnosis_data;


SELECT TOP 5 *
FROM clean.cancer_diagnosis_data;
GO

CREATE OR ALTER VIEW clean.vw_cancer_patients AS
SELECT *
FROM clean.cancer_diagnosis_data;
GO


SELECT TOP 10 *
FROM clean.vw_cancer_patients;


SELECT *
FROM clean.cancer_diagnosis_data;

SELECT *
FROM clean.cancer_diagnosis_data;


SELECT *
FROM clean.cancer_diagnosis_data
FOR JSON AUTO;
