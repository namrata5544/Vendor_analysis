create or replace view vendor_summary as
with FreightSummary as(
select "VendorNumber",round(sum("Freight"::numeric),2)as FreightCost
from vendor_invoice
group by "VendorNumber"
),
PurchaseSummary as(
select p."VendorNumber",
p."VendorName",
p."Brand",
p."Description",
p."PurchasePrice",
pp."Price" as ActualPrice,
pp."Volume",
round(sum(p."Quantity"::numeric),2)as totalpurchasequantity,
round(sum(p."Dollars"::numeric),2)as totalpurchasedollars
from purchases p
join purchase_prices pp
on p."Brand"=pp."Brand"
where p."PurchasePrice">0
group by p."VendorNumber",p."VendorName",p."Brand",p."Description",p."PurchasePrice",pp."Price",pp."Volume"
),
SalesSummary as(
select "VendorNo","Brand",round(sum("SalesQuantity"::numeric),2)as totalsalesquantity,
round(sum("SalesDollars"::numeric),2)as totalsalesdollars, round(sum("SalesPrice"::numeric),2)as totalsalesprice, round(sum("ExciseTax"::numeric),2)as totalexcisetax
from sales
Group by "VendorNo", "Brand"
)

select 
	ps."VendorNumber", ps."VendorName", ps."Brand", ps."Description",ps."PurchasePrice", 
	ps."Volume",ps."totalpurchasequantity",ps."totalpurchasedollars",ss."totalsalesquantity",
	ss."totalsalesdollars", ss."totalsalesprice", ss."totalexcisetax",fs."freightcost"
from PurchaseSummary ps
Left Join SalesSummary ss
on ps."VendorNumber"=ss."VendorNo"
and ps."Brand"=ss."Brand"
left join FreightSummary fs
on ps."VendorNumber"=fs."VendorNumber"
order by ps."totalpurchasedollars" desc

select *from vendor_summary limit 20;
