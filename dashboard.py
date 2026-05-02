{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "9f95544d-12f4-4a11-9319-82305e1151b9",
   "metadata": {},
   "outputs": [],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "import plotly.express as px"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "a4e76ad3-362a-4e4e-9d9d-d657f9c082a8",
   "metadata": {},
   "outputs": [],
   "source": [
    "df=pd.read_csv('stocks_cleaned.csv',index_col=0,parse_dates=True)\n",
    "returns=df.pct_change()*100\n",
    "returns=returns.dropna()\n",
    "stocks=df.columns.tolist()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "2a7162c1-dbd7-4fb4-b896-44d0130cfe83",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-05-01 19:50:02.657 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.661 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.665 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.667 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.670 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.676 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.680 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.682 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.685 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.688 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.690 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.693 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.696 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.699 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.701 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.703 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.706 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.709 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.711 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.830 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.833 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.836 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.838 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.840 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.843 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.846 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.848 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.973 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.975 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.978 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.981 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.983 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.985 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.988 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:02.991 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.148 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.151 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.154 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.156 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.160 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.163 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.168 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.171 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.263 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.265 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.268 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.270 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.272 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.274 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.276 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.279 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.317 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.320 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-05-01 19:50:03.329 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 5,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "st.title(\"Market Pulse - Stock Analysis Dashboard\")\n",
    "st.markdown(\"An interactive stock analysis dashboard built with Python\")\n",
    "\n",
    "#sidebar\n",
    "st.sidebar.header(\"Select stock\")\n",
    "selected_stock = st.sidebar.selectbox(\"Choose a stock:\", stocks)\n",
    "\n",
    "#price trend\n",
    "st.subheader(f\" {selected_stock} - Price Trend\")\n",
    "fig1 = px.line(df, x=df.index, y=selected_stock,\n",
    "               title=f\"{selected_stock} Closing Price (2023-25)\")\n",
    "st.plotly_chart(fig1)\n",
    "\n",
    "#daily returns\n",
    "st.subheader(f\" {selected_stock} - Daily Returns\")\n",
    "fig2 = px.histogram(returns, x=selected_stock, nbins=60,\n",
    "                    title=f\"{selected_stock} Daily Returns Distribution\")\n",
    "st.plotly_chart(fig2)\n",
    "\n",
    "#moving average\n",
    "st.subheader(f\" {selected_stock} - 30 Day Moving Average\")\n",
    "ma_df = pd.DataFrame({\n",
    "    'Price': df[selected_stock],\n",
    "    '30-Day MA': df[selected_stock].rolling(30).mean()\n",
    "})\n",
    "fig3 = px.line(ma_df, title=f\"{selected_stock} - Moving Average\")\n",
    "st.plotly_chart(fig3)\n",
    "\n",
    "#correlation heatmap\n",
    "st.subheader(\"Correlation Heatmap\")\n",
    "fig4 = px.imshow(returns.corr().round(2), text_auto=True,\n",
    "                 color_continuous_scale='RdBu_r',\n",
    "                 title=\"Stock Returns Correlation\")\n",
    "st.plotly_chart(fig4)\n",
    "\n",
    "st.subheader(\"Summary Statistics\")\n",
    "st.dataframe(df.describe().round(2))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "97205b39-445f-4508-8741-dc43e9641843",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "<Popen: returncode: None args: ['streamlit', 'run', 'dashboard.py']>"
      ]
     },
     "execution_count": 6,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import subprocess\n",
    "subprocess.Popen(['streamlit', 'run', 'dashboard.py'])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8086bffd-b740-4aca-8445-afbc6eded594",
   "metadata": {},
   "outputs": [],
   "source": [
    "!streamlit run dashboard.py"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1df2c2f9-9346-4809-85a4-0ec168c75c44",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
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
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
