package com.example.pest_management.repository;

import com.example.pest_management.entity.Order;
import com.example.pest_management.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Repository
public interface OrderRepository extends JpaRepository<Order, Long> {
    List<Order> findByUserOrderByOrderDateDesc(User user);

    List<Order> findAllByOrderByOrderDateDesc();

    int countByUserAndIsViewedFalse(User user);

    @Modifying
    @Transactional
    @Query("UPDATE Order o SET o.isViewed = true WHERE o.user = :user AND o.isViewed = false")
    void markAllOrdersAsViewed(@Param("user") User user);
}