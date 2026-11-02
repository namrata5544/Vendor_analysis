{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "3cfe9906-c3de-4876-b2d1-7dbc0d65b125",
   "metadata": {},
   "source": [
    "# Scripting file "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "4279bc6e-d72f-4f70-bd57-a73d752e5020",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "from sqlalchemy import create_engine\n",
    "import logging\n",
    "\n",
    "# logging\n",
    "logging.basicConfig(\n",
    "    filename=\"logs/refresh_vendor_sales_summary.log\",\n",
    "    level=logging.INFO,\n",
    "    format=\"%(asctime)s-%(levelname)s-%(message)s\"\n",
    ")\n",
    "\n",
    "#db connection\n",
    "engine=create_engine(\"postgresql+psycopg2://postgres:2K22ep103@localhost/Vendor Performance\")\n",
    "\n",
    "def refresh_vendor_sales_summary():\n",
    "    logging.info(\"starting vendor sales summary refresh\")\n",
    "    #read from View\n",
    "    df=pd.read_sql(\"select*from vendor_summary\",engine)\n",
    "    #cleaning\n",
    "    df.fillna(0,inplace=True)\n",
    "    df[\"VendorName\"]=df[\"VendorName\"].str.strip()\n",
    "    df[\"Description\"]=df[\"Description\"].str.strip()\n",
    "\n",
    "    #feature engineering\n",
    "    df[\"GrossProfit\"]=df[\"totalsalesdollars\"]-df[\"totalpurchasedollars\"]\n",
    "    df[\"ProfitMargin\"]=(df[\"GrossProfit\"]/df[\"totalsalesdollars\"])*100\n",
    "    df[\"SalestoPurchaseRatio\"]=df[\"totalsalesdollars\"]/df[\"totalpurchasedollars\"]\n",
    "\n",
    "    #write back to DB\n",
    "    df.to_sql(name=\"vendor_sales_summary\",con=engine,if_exists=\"replace\",index=False)\n",
    "    logging.info(\"vendor_sales_summary refreshed successfully\")\n",
    "\n",
    "if __name__==\"__main__\":\n",
    "    refresh_vendor_sales_summary()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d80d77b6-4b83-4355-96ea-060b00a4aaf0",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "fef65650-18f5-4200-b1a3-a9c1454b1762",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.4"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
