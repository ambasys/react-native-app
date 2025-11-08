"use client"
import React from 'react'
import styles from './footer.module.css'
import Image from 'next/image';
const Footer = () => {
  console.log("Hello World");
  
  return (
    <div className={styles.container}>
        <div>@2025 Lamamia. All rights reserved,</div>
        <div className={styles.social}>
          <Image src='/1.png' width={15} className={styles.icon} height={15} alt='Lama Dev'/>
          <Image src='/2.png' width={15} className={styles.icon} height={15} alt='Lama Dev'/>
        </div>
    </div>
  )
}

export default Footer