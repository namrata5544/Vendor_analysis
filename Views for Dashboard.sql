create view brand_performance as 
select
	"Description" as brand,
	sum("totalsalesdollars")as total_sales,
	sum("totalpurchasedollars")as total_purchase,
	sum("GrossProfit")as gross_profit,
	case
		when sum("totalsalesdollars")=0 then null
		else sum("GrossProfit")*100.0/sum(totalsalesdollars)
	end as profit_margin
from vendor_sales_summary
group by "Description";

create or replace view purchase_contribution as
select
	"VendorName",
	sum("totalpurchasedollars")as purchase_value
from vendor_sales_summary
group by "VendorName";

create view vendor_performance as
select
	"VendorName",
	sum(totalsalesdollars)as total_sales,
	sum(totalpurchasedollars)as total_purchase,
	sum("GrossProfit")as gross_profit
from vendor_sales_summary
group by "VendorName";


select * from vendor_sales_summary limit 10