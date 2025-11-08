import React from 'react'
import styles from './page.module.css'
import {notFound} from "next/navigation"

async function getData(id){

  const res = await fetch(`https://jsonplaceholder.typicode.com/posts/${id}`,{
    /*next:{revalidate:10}*/cache:"no-store",
  });
  
  if(!res.ok){
    return notFound()
  }
  return res.json();
}

const Post = async({params}) => {
  const data = await getData(params.id);
  return (
    <div className={styles.container}>
      <div className={styles.top}>
        <div className={styles.info}>
          <h1 className={styles.title}>
            {data.title}
          </h1>
          <p className={styles.desc}>
            Lorem, ipsum dolor sit amet consectetur adipisicing elit. Molestias asperiores beatae voluptatem eveniet dolorum voluptates voluptate, iure esse a officia. Quam fugit dolor sit architecto at molestiae voluptates ad quo?
          </p>
          
        </div>
      </div>
    </div>
  )
}

export default Post
