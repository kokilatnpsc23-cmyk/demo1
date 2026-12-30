import streamlit as st;
st.title("This is my cart2insight project")

st.header("Product Sales and Delivery Monitoring")
st.header("First Analyse Customer Dataset")
st.markdown("<u><i>Introducing Customers Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive customer dataset table")
import pandas as pd
df = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/olist_customers_dataset.csv");

st.dataframe(df,use_container_width = True)

st.info("Customer dataset contains Rows=99,441 and Columns = 5")  

import plotly.express as px

st.info("To describe the data distribution for a particular column in Customer Dataset")
agree = st.checkbox("I agree to check for column customer state")
if agree:
     st.subheader("customer statewise distribution")   
     category_counts = df['customer_state'].value_counts()  
     st.bar_chart(category_counts)
     st.caption("This is the Bar Chart for categorical column Customer State")
     st.subheader("My Dashboard")
     st.subheader("welcome to dashboard")
     st.markdown("""
          Here i have analysed customer dataset table:
          **Customers are mostly from <u>Sao Paulo</u> in Brazil.**
          **Nearly 41746 customers are in Sao Paulo.**
          **Next comes in the line is <u>Rio de Janeiro</u> which has some 12852 customers.**
          **Thirdly comes <u>Minas Gerais</u> which has some 11635 customers.**,
          """,unsafe_allow_html= True)
else:
      st.write("please check the box to proceed") 

      

st.subheader("Frequency Table (Counts)")   
crosstab = pd.crosstab(df['customer_state'],df['customer_city'], margins = True,margins_name ='Total')
st.dataframe(crosstab,use_container_width=True)
st.caption("Bivariate Analyses For Two Categorical Column")
st.markdown(""" 
          **Nearly 4119 cities are getting orders through this marketing process.**
          **Each state has specific number of cities which is taking orders.**
          **Frequency count display the total number of cities for each state.**
""")

st.header("Analysing Orders Dataset")
st.markdown("<u><i>Introducing Orders Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive Orders dataset table")
import pandas as pd;
df1 = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/olist_orders_dataset.csv");

st.dataframe(df1,use_container_width = True)   

st.markdown("""2.<u>understanding the Orders table</u>""",unsafe_allow_html = True)
rows,cols =df1.shape
st.write(f"Total Rows:**{rows}**")
st.write(f"Total Columns:**{cols}**")

df1['order_purchase_timestamp'] = pd.to_datetime(df1['order_purchase_timestamp'])
df1['order_approved_at'] = pd.to_datetime(df1['order_approved_at'])
df1['order_delivered_carrier_date'] = pd.to_datetime(df1['order_delivered_carrier_date'])
df1['order_delivered_customer_date'] = pd.to_datetime(df1['order_delivered_customer_date'])
df1['order_estimated_delivery_date'] = pd.to_datetime(df1["order_estimated_delivery_date"])

if df1.isnull().values.any():
   df1['order_approved_at'] = df1['order_approved_at'].bfill()
   df1['order_delivered_carrier_date'] = df1['order_delivered_carrier_date'].bfill()
   df1['order_delivered_customer_date'] = df1['order_delivered_customer_date'].bfill()
   

st.info("To describe the data distribution for a particular column in Order Dataset")
agree = st.checkbox("I agree to check for column order status")
if agree:
     st.subheader("Status Of Order distribution")  
     counts =df1['order_status'].value_counts()
     st.bar_chart(counts,color='green')
     st.caption("This is the Bar Chart for categorical column Order Status")

     delivery_count = (df1["order_status"] == "delivered").sum()
     canceled_count =(df1["order_status"] == "canceled").sum()
     
     with st.popover("View Order Status"):
         col1, col2 = st.columns([2,1])
         col1.metric("Delivered",delivery_count)
         col2.metric("Cancelled",canceled_count)
  
     st.info("Total number of Delivered Ordered Items are 96478 all round Brazil")     

df1['delivery_days'] = (df1['order_delivered_customer_date'] - df1['order_approved_at']).dt.days.astype(int)

df1 = df1.reset_index(drop = True)
st.subheader('Average days the order takes to reach the customer')
st.dataframe(df1[['order_approved_at','order_delivered_customer_date','delivery_days']])
avg_delivery_days =df1["delivery_days"].mean()
st.metric(label= 'Average Delivery Days',value = f"{avg_delivery_days:.1f} days") 
st.info("Averagely a Order takes 13 days to deliver to a Customer")   



st.markdown("<u><i>Introducing ORDER ITEMS Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive order item dataset table")
import pandas as pd
df2 = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/olist_order_items_dataset.csv");

st.dataframe(df2,use_container_width = True)

st.markdown("""3.<u>understanding the Orders Items table</u>""",unsafe_allow_html = True)
rows,cols =df2.shape
st.write(f"Total Rows:**{rows}**")
st.write(f"Total Columns:**{cols}**")

df2['shipping_limit_date'] = pd.to_datetime(df2['shipping_limit_date'])

import plotly.express as px

st.subheader("Product Price Distribution")

filtered_df2 = df2[df2['price'] < 50]

fig = px.histogram(
      filtered_df2,
      x='order_item_id',
      y='price',
      nbins=25,
      title ='Order Item ID vs Price',
      labels ={"order_item_id" : "Order Item ID","price" : "Price (R$)"},
)


fig.update_layout(bargap = 0.05,showlegend = False)
st.plotly_chart(fig,use_container_width= True)
st.info("Nearly 1million order item has been shipped which cost less than R$50 reais and maximum transport value is R$409 reais")

st.markdown("<u><i>Introducing ORDER PAYMENTS Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive order payments dataset table")
import pandas as pd
df3 = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/olist_order_payments_dataset.csv");

st.dataframe(df3,use_container_width = True)
st.markdown("""4.<u>understanding the Order Payments table</u>""",unsafe_allow_html = True)
rows,cols =df3.shape
st.write(f"Total Rows:**{rows}**")
st.write(f"Total Columns:**{cols}**")


st.subheader("Payment Type Distribution")
unique_payment = df3['payment_type'].value_counts().reset_index()
unique_payment.columns = ["Payment Type","Count"]

import plotly.express as px

fig = px.pie(
    unique_payment,
    values = 'Count',
    names= 'Payment Type',
    title = 'Share of Payment Methods',
)

fig.update_traces(textposition = 'inside', textinfo = 'percent+label')

st.plotly_chart(fig,use_container_width= True)

st.info("76,875 Customers in Brazil uses Credit Card to pay the Bill")


st.markdown("<u><i>Introducing ORDER Reviews Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive order payments dataset table")
import pandas as pd
df4 = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/olist_order_reviews_dataset.csv");

df4 = df4.drop(columns = ['review_comment_title','review_comment_message'])
df4['review_creation_date']=pd.to_datetime(df4['review_creation_date'], format = '%Y-%m-%d %H:%M:%S')
df4['review_answer_timestamp'] = pd.to_datetime(df4['review_answer_timestamp'], format = '%Y-%m-%d %H:%M:%S')

st.dataframe(df4,use_container_width = True)
st.markdown("""5.<u>understanding the Order Payments table</u>""",unsafe_allow_html = True)
rows,cols =df4.shape
st.write(f"Total Rows:**{rows}**")
st.write(f"Total Columns:**{cols}**")


st.subheader("Review Score Distribution")
score_counts = (
   df4['review_score']
   .value_counts()
   .reindex([1,2,3,4,5],fill_value = 0)
   .reset_index()
)   
score_counts.columns = ["Review Score","Count"]

score_counts["Review Score"] = score_counts["Review Score"].astype(str)

import plotly.express as px

fig = px.pie(
    score_counts,
    values = 'Count',
    names= 'Review Score',
    title = 'Distribution of Review Score',
    category_orders = {"Review Score" : ["1 star","2 star","3 star","4 star","5 star"]},
)

fig.update_traces(textposition = 'inside', textinfo = 'percent+label')

st.plotly_chart(fig,use_container_width= True)

st.info("out of 99,224 Customers 57,549 customers has given 5STARS")

st.markdown("<u><i>Introducing Products Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive order payments dataset table")
import pandas as pd
df5 = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/olist_products_dataset.csv");

mode_value =df5['product_category_name'].mode()[0]
df5['product_category_name'] = df5['product_category_name'].fillna(mode_value)
df5['product_name_lenght']   = df5["product_name_lenght"].fillna(df5['product_name_lenght'].median())
df5['product_description_lenght'] =df5["product_description_lenght"].fillna(df5["product_description_lenght"].median())
df5['product_photos_qty'] = df5['product_photos_qty'].fillna(df5["product_photos_qty"].median())
df5['product_weight_g'] = df5['product_weight_g'].fillna(df5['product_weight_g'].median())
df5['product_length_cm'] = df5['product_length_cm'].fillna(df5['product_length_cm'].median())
df5['product_height_cm'] = df5['product_height_cm'].fillna(df5['product_height_cm'].median())
df5['product_width_cm'] = df5['product_width_cm'].fillna(df5['product_width_cm'].median())

st.markdown("<u><i>Introducing Products Name Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive Products Name dataset table")
import pandas as pd
df6 = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/product_category_name_translation.csv");
st.dataframe(df6,use_container_width = True)
st.markdown("""6.<u>understanding the Product Name table</u>""",unsafe_allow_html = True)
rows,cols =df6.shape
st.write(f"Total Rows:**{rows}**")
st.write(f"Total Columns:**{cols}**")


selected_name = st.selectbox("Select Brazil Product Name:",df6['product_category_name'].unique()
)

english_name = df6.loc[df6['product_category_name'] == selected_name,
               'product_category_name_english',
].values[0]

st.success(f"English Translation: {english_name}")


st.markdown("<u><i>Introducing Sellers Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive Sellers dataset table")
import pandas as pd
df7 = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/olist_sellers_dataset.csv");

st.dataframe(df7,use_container_width = True)
st.markdown("""7.<u>understanding the Product Name table</u>""",unsafe_allow_html = True)
rows,cols =df7.shape
st.write(f"Total Rows:**{rows}**")
st.write(f"Total Columns:**{cols}**")

st.subheader("Top 10 Seller Cities")

top_10_cities= df7['seller_city'].value_counts().head(10).reset_index()
top_10_cities.columns =['City','Count']

fig = px.bar(
    top_10_cities,
    x='Count',
    y='City',
    orientation='h',
    color_discrete_sequence=['#FF4B4B']
)
fig.update_layout(yaxis={'categoryorder': 'total ascending'})

st.plotly_chart(fig,use_container_width= True)
st.info('These are the Top 10 cities where sales taking place in Brazil')

st.markdown("<u><i>Introducing Geolocation Dataset.</i></u>",unsafe_allow_html=True)
st.write("Its an interactive Geolocation dataset table")
import pandas as pd
df8 = pd.read_csv("C:/Users/Dell/OneDrive/Documents/project1csvfiles/olist_geolocation_dataset.csv");

df8 = df8.drop_duplicates(keep = False)

st.dataframe(df8,use_container_width = True)
st.markdown("""8.<u>understanding the geolocation table</u>""",unsafe_allow_html = True)
rows,cols =df8.shape
st.write(f"Total Rows:**{rows}**")
st.write(f"Total Columns:**{cols}**")

st.subheader("Its a Geolocation Map of Brazil")
if st.button('Show Location',type= "primary"):
        import pydeck as pdk
        layer = pdk.Layer(
            'ScatterplotLayer',
            data=df8,
            get_posistion=['geolocation_lat','geolocation_lng'],
            get_color =[255,75,75,140],
            get_radius =100,
            radius_min_pixels =1,
            radius_max_pixels =5,
            pickable = False
        )

        view_state = pdk.ViewState(
           latitude= df8['geolocation_lat'].mean(),
           longitude=df8['geolocation_lng'].mean(),
           zoom=5,
           pitch=0
        )


        st.pydeck_chart(pdk.Deck(
           layers=[layer],
           initial_view_state=view_state
        ))





import streamlit as st
import pymysql

# ---------------------------------------------------------
# DATABASE CONNECTION
# ---------------------------------------------------------
def get_connection():
    """Create and return a connection to the MySQL database."""
    return pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="kokila23",  # Replace with your MySQL password
        database="cart_insight",
        cursorclass=pymysql.cursors.DictCursor
    )


# ---------------------------------------------------------
# CRUD FUNCTIONS (Returning data instead of printing)
# ---------------------------------------------------------
def add_customer(customer_id,customer_unique_id,customer_zip_code_prefix,customer_city,customer_state):
    query = "INSERT INTO olist_customers_dataset(customer_id,customer_unique_id,customer_zip_code_prefix,customer_city,customer_state) values(%s,%s,%s,%s,%s)"
    with get_connection() as connection:
            with connection.cursor() as cursor:
                affected_rows = cursor.execute(query, (customer_id,customer_unique_id,customer_zip_code_prefix,customer_city,customer_state))
            connection.commit()
    return affected_rows

def read_customer():
    query = "SELECT * FROM olist_customers_dataset ORDER BY customer_id"
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()


def update_customer(customer_id,customer_state):
    query = "UPDATE olist_customers_dataset SET customer_state = %s WHERE customer_id = %s"
    with get_connection() as connection:
        with connection.cursor() as cursor:
            affected_rows = cursor.execute(query, (customer_state, customer_id))
        connection.commit()
    return affected_rows


def delete_customer(customer_id):
    query = "DELETE FROM olist_customers_dataset WHERE customer_id = %s"
    with get_connection() as connection:
        with connection.cursor() as cursor:
            affected_rows = cursor.execute(query, (customer_id))
        connection.commit()
    return affected_rows


# ---------------------------------------------------------
# STREAMLIT USER INTERFACE
# ---------------------------------------------------------
st.title("Customer Management System")

# Sidebar menu (replaces the while loop and choice input)
menu = st.sidebar.selectbox(
    "Choose an Action",
    ["View Customer", "Create Customer", "Update Customer State", "Delete Customer"]
)

try:
    # 1. READ
    if menu == "View Customer":
        st.subheader("All Customers Records")
        customers = read_customer()

        if customers :
            st.dataframe(customers, use_container_width=True)
        else:
            st.info("No customer records found.")

    # 2. CREATE
    elif menu == "Create Customer":
        st.subheader("Add a New Customer")

        with st.form("create_form", clear_on_submit=True):
            customer_id = st.text_input("Customer ID")
            customer_unique_id = st.text_input("Customer Unique ID")
            customer_zip_code_prefix = st.text_input("Zip Code")
            customer_city = st.text_input("City")
            customer_state = st.text_input("State")
            submitted = st.form_submit_button("Add Customer")

            if submitted:
                  insert = add_customer(customer_id,customer_unique_id,customer_zip_code_prefix,customer_city,customer_state) 
                  if insert : 
                    st.success(f"Customer information added successfully!")
                           
                
    # 3. UPDATE
    elif menu == "Update Customer State":
        st.subheader("Update Customer State")

        with st.form("update_form"):
            customer_id =st.text_input("customer ID")
            customer_state = st.text_input("customer state")
            submitted = st.form_submit_button("Update Customer")

            if submitted:
                updated = update_customer(customer_id, customer_state)
                if updated:
                    st.success(f"Updated Customer ID {customer_id} to State {customer_state}!")
                else:
                    st.error("Customer ID not found.")

    # 4. DELETE
    elif menu == "Delete Customer":
        st.subheader("Delete a Customer")

        with st.form("delete_form"):
            customer_id = st.text_input("Customer ID to Delete")
            confirm = st.checkbox("I confirm I want to permanently delete this customer ID")
            submitted = st.form_submit_button("Delete Customer")

            if submitted:
                if confirm:
                    deleted = delete_customer(customer_id)
                    if deleted:
                        st.success(f"Customer ID {customer_id} deleted successfully!")
                    else:
                        st.error("Customer ID not found.")
                else:
                    st.warning("Please check the confirmation box before deleting.")

except pymysql.MySQLError as error:
    st.error(f"MySQL Database Error: {error}")
