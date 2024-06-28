
truncate table data_cnif_dimensionindicator
go

delete from data_cnif_indicator
go

DBCC CHECKIDENT ('dbo.data_cnif_indicator', RESEED, 0);
GO

delete from data_cnif_dimension
go

DBCC CHECKIDENT ('dbo.data_cnif_dimension', RESEED, 0);
GO