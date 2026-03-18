Matplotlib
    • It is a library in python used to visualise data. It makes data easy to understand.
    • It provides functions to create and customize plots
    • MatPlotLib= mathematics plotting library
    • It has 2 parts
        ◦ pyplot is the simple, user-friendly interface of matplotlib
        ◦ pylab is a combination of numpy and pyplot. It is currantly not used or available
    • Types of plots
        ◦ Line chart
        ◦ Bar chart
        ◦ Scatter Plot
        ◦ Pie Plot
	Intro:
    • What is fig
    • What is axis
        ◦ x-axis
        ◦ y-axis
    • What is markers
    • What is legend
	Simple Plotting
    • Title - Name of the plot
    • Xlable – Name of X axis
    • Ylable – Name of Y axis
    • Plot – function to plot the visual
    • Show – function to display the visual



	Parameters:
    • Marker – Symbol that points the data
        ◦ style = ‘o’, ‘s’, ‘d’, ‘h’, ‘p’, ‘x’, ‘*’, ............
        ◦ color
            ▪ mec
            ▪ mfc
        ◦ Size(mm)
    • Line
        ◦ linestyle(‘dotted’, ’dashed’, ’dashdot’, ’solid’)
        ◦ linewidth,
    • Font Properties
        ◦ Fontstyle = ‘normal’, ‘italic’, ‘oblique’
        ◦ color = ‘r’, ‘b’, hex like #CE600B
        ◦ size = 1,10,50 px
    • Grid
        ◦ grid(axis=’x’), grid(axis=’y’),grid(axis=’)
    • Subplots
        ◦ plt.subplot(rows,columns,index) – creating a visual in figure
        ◦ Suptitle() - ultimate title of frame
        ◦ figure – combination of frames
    • Legend-Tag line of data
        ◦ Lable
        ◦ Loc
        ◦ Facecolor
        ◦ edgecolor
        ◦ shadow
        ◦ plt.grid(loc=1,facecolor=’r’,edgecolor=’k’,shadow=True/False)
	Scatter Plot
    • Shows Relation between 2 variables
    • Identifies Patterns & Trends
    • Detect Outliers
    • Used in Data Analytics & Predictions
    • Alpha – opacity, ranges from 0 to 1
