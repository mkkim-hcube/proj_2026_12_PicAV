import streamlit as st



# run this from terminal: streamlit run st_test.py



st.title('Hellooooo world!!!')

import streamlit as st

st.header("_Streamlit_ is :blue[cool] :sunglasses:")
st.header("This is a header with a divider", divider="gray")
st.header("These headers have rotating dividers", divider=True)
st.header("One", divider=True)
st.header("Two", divider=True)
st.header("Three", divider=True)
st.header("Four", divider=True)
st.header("Header with an icon", icon=":material/home:")


st.markdown("*Streamlit* is **really** ***cool***.")
st.markdown('''
    :red[Streamlit] :orange[can] :green[write] :blue[text] :violet[in]
    :gray[pretty] :rainbow[colors] and :blue-background[highlight] text.''')
st.markdown("Here's a bouquet &mdash;\
            :tulip::cherry_blossom::rose::hibiscus::sunflower::blossom:")

multi = '''If you end a line with two spaces,
a soft return is used for the next line.

Two (or more) newline characters in a row will result in a hard return.
'''
st.markdown(multi)


picfile = st.file_uploader('Choose a file', type=['png', 'jpg'])
st.image(
    picfile,
    caption="Sunrise by the mountains",
    alt="Sunrise over a mountain ridge",
)


# video_file = open("/home/mkpaulkim/Dropbox/Camera Uploads/bbb.mp4", "rb")
# video_bytes = video_file.read()

# st.video(video_bytes, alt="A timelapse of a city skyline at sunset")




