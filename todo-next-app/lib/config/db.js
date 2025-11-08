import mongoose from "mongoose"

export const connectDB=async () => {
    await mongoose.connect('mongodb+srv://blog:blog@cluster0.3kzq6x7.mongodb.net/to-do-app')
    console.log("DB Connected");
    
}