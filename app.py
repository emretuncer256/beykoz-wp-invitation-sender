import streamlit as st
import pandas as pd
from urllib.parse import quote
from utils import *
from unicode_tr import unicode_tr as utr
import humanize

humanize.i18n.activate('tr')

st.set_page_config(
    page_title='Beykoz Üniversitesi - WhatsApp Kulüp Mesaj Gönderici', 
    page_icon='🤖',
    layout='wide'
)

st.title('📫WhatsApp Kulüp Mesaj Gönderici')
st.write('Bu uygulama ile Beykoz Üniversitesi\'nde kulübünüze katılan öğrencilere WhatsApp davet mesajı gönderebilirsiniz.')

with st.sidebar:
    st.header('⚙️Ayarlar')
    message = st.text_area('💬Mesaj', value=default_template['message'], height=300, key='message', help='Mesajınızı yazın. `{name}` öğrencinin adı, `{link}` grup/topluluk linki olarak otomatik doldurulur. Bunlara dikkat edin. Mesajınızı ona göre düzenleyin.')
    link = st.text_input('🔗Link', value=default_template['link'], key='link', help='WhatsApp grup/topluluk linki')

    st.divider()
    st.header('Nasıl Kullanılır❓')
    st.success('Önce WhatsApp Web’e giriş yapın: [WhatsApp Web](https://web.whatsapp.com)', icon='🔐')
    st.markdown("""
    1. OIS kulüp panelinden öğrenci listesini excel formatında indirin ve buraya yükleyin.
    2. `Mesaj` alanına metni yazın. `{name}` öğrencinin adı, `{link}` grup/topluluk linki olarak otomatik doldurulur. Mesajınızı buna göre düzenleyin.
    3. `Link` alanına grup/topluluk linkinizi girin.
    4. Öğrenciler en yeni üyeden eskiye doğru listelenir. İsimlerin yanında sistemdeki numara görünür. `Tel (E.164)` numaranın standart biçimidir; gerekirse elle düzeltin. Bazı yabancı/eksik numaralar olabilir.
    5. `Mesajı Gönder`e tıklayın. WhatsApp Web açılır; mesaj otomatik yazılır ve gönderime hazırdır.
    """)


df = st.file_uploader('Öğrenci Listesi', type=['xlsx'], key='file')
if df is None:
    st.stop()

try:
    df = pd.read_excel(df, dtype=str, index_col='Id')
    df['Başvuru Tarihi'] = pd.to_datetime(df['Başvuru Tarihi'])
    df.sort_values(by='Başvuru Tarihi', ascending=False, inplace=True)
    df['Tel (E.164)'] = df['Cep Tel'].apply(normalize_tr_phone)
except Exception as e:
    st.error(f'Lütfen geçerli bir dosya yükleyin. Bulunması gereken sütunlar: `Adı`, `Soyadı`, `Başvuru Tarihi`, `Cep Tel`.')
    st.stop()

with st.expander('Öğrenci Listesi', expanded=False):
    st.dataframe(df, width='stretch')

col1, col2, col3, col4, col5 = st.columns(5)
col1.write(':green[Adı]')
col2.write(':green[Başvuru Tarihi]')
col3.write(':green[Cep Tel]')
col4.write(':green[Tel (E.164)]')
col5.write(':green[Mesajı Gönder]')

for index, row in df.iterrows():
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        name = row['Adı'] + ' ' + row['Soyadı']
        st.text(utr(name).title())
    with col2:
        applied = row['Başvuru Tarihi']
        st.text(humanize.naturaltime(applied), help=applied.strftime('%d.%m.%Y %H:%M'))
    with col3:
        st.write(row['Cep Tel'])
    with col4:
        tel = st.text_input('Tel (E.164)', value=row['Tel (E.164)'], key=f'tel-{index}', help='Standart formata getirilmiş numara. Eğer hata varsa elle düzeltin.')
    with col5:
        fname = utr(row['Adı']).title()
        msg = message.format(name=fname, link=link)
        wp_link = f'https://wa.me/{tel}?text={quote(msg)}'
        st.link_button('Mesajı Gönder', wp_link, width='stretch', icon=':material/send:', disabled=tel is None)
    st.divider()
